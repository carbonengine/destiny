//! Assemble a relocatable Linux Carbon runtime from the Release build and its vcpkg tree.
use crate::{Result, external, fail};
use std::ffi::OsStr;
use std::fs;
use std::io::{self, ErrorKind};
use std::os::unix::fs::{PermissionsExt, symlink};
use std::path::{Path, PathBuf};

fn at(path: &Path, error: io::Error) -> io::Error {
    io::Error::new(error.kind(), format!("{}: {error}", path.display()))
}

fn entries(path: &Path) -> Result<Vec<PathBuf>> {
    let mut paths = fs::read_dir(path)
        .map_err(|e| at(path, e))?
        .map(|entry| entry.map(|entry| entry.path()))
        .collect::<io::Result<Vec<_>>>()?;
    paths.sort_unstable();
    Ok(paths)
}

fn name(path: &Path) -> &OsStr {
    path.file_name()
        .expect("directory entries have a file name")
}

fn unlink_existing(path: &Path) -> Result<()> {
    match fs::remove_file(path) {
        Ok(()) => Ok(()),
        Err(e) if e.kind() == ErrorKind::NotFound => Ok(()),
        Err(e) => Err(at(path, e).into()),
    }
}

fn directory(path: &Path) -> Result<()> {
    if path.is_symlink() {
        unlink_existing(path)?;
    }
    fs::create_dir_all(path).map_err(|e| at(path, e))?;
    Ok(())
}

fn install(src: &Path, dst: &Path, mode: Option<u32>) -> Result<()> {
    let parent = dst
        .parent()
        .ok_or_else(|| fail("package file needs a parent directory"))?;
    let staged = tempfile::NamedTempFile::new_in(parent)?;
    fs::copy(src, staged.path()).map_err(|e| at(src, e))?;
    if let Some(mode) = mode {
        staged
            .as_file()
            .set_permissions(fs::Permissions::from_mode(mode))?;
    }
    staged.persist(dst).map_err(|e| at(dst, e.error))?;
    Ok(())
}

/// Tar excludes the named directories at the root of each input and bytecode caches anywhere.
fn copy_entry(source: &Path, target: &Path, skip_at_root: &[&str]) -> Result<()> {
    let metadata = fs::symlink_metadata(source).map_err(|e| at(source, e))?;
    if metadata.is_symlink() {
        let link = fs::read_link(source)?;
        unlink_existing(target)?;
        symlink(link, target).map_err(|e| at(target, e))?;
    } else if metadata.is_dir() {
        directory(target)?;
        for child in entries(source)? {
            let leaf = name(&child);
            if leaf != "__pycache__" && !skip_at_root.iter().any(|skip| leaf == *skip) {
                copy_entry(&child, &target.join(leaf), &[])?;
            }
        }
        fs::set_permissions(target, metadata.permissions())?;
    } else if metadata.is_file() {
        install(source, target, None)?;
    } else {
        return Err(fail(format!(
            "unsupported runtime input {}",
            source.display()
        )));
    }
    Ok(())
}

fn libraries(source: &Path, target: &Path, extensions: bool) -> Result<()> {
    let mut found = false;
    for file in entries(source)? {
        let leaf = name(&file);
        let text = leaf.to_string_lossy();
        let matches = if extensions {
            text.ends_with(".so")
        } else {
            text.contains(".so")
        };
        if !matches {
            continue;
        }
        found = true;
        if !extensions && (text.starts_with("libgtest") || text.starts_with("libgmock")) {
            continue;
        }
        copy_entry(&file, &target.join(leaf), &[])?;
    }
    if !found {
        return Err(fail(format!("no shared libraries in {}", source.display())));
    }
    Ok(())
}

fn notices(build: &Path, deps: &Path, destination: &Path) -> Result<()> {
    let share = deps.join("share");
    if share.is_dir() {
        for port in entries(&share)? {
            let src = port.join("copyright");
            if src.is_file() {
                let out = destination.join(name(&port));
                directory(&out)?;
                install(&src, &out.join("copyright"), Some(0o644))?;
            }
        }
    }
    let cache = build.join("CMakeCache.txt");
    let text = fs::read_to_string(&cache).map_err(|e| at(&cache, e))?;
    let Some(root) = text
        .lines()
        .find_map(|s| s.strip_prefix("Z_VCPKG_ROOT_DIR:INTERNAL="))
        .filter(|r| !r.is_empty())
    else {
        return Ok(());
    };
    let trees = Path::new(root).join("buildtrees");
    if trees.is_dir() {
        for port in entries(&trees)? {
            let leaf = name(&port);
            if !(leaf == "greenlet" || leaf.as_encoded_bytes().starts_with(b"carbon-"))
                || !port.join("src").is_dir()
            {
                continue;
            }
            for version in entries(&port.join("src"))? {
                if !name(&version).as_encoded_bytes().ends_with(b".clean") || !version.is_dir() {
                    continue;
                }
                for src in entries(&version)? {
                    if name(&src).as_encoded_bytes().starts_with(b"LICENSE") && src.is_file() {
                        let out = destination.join(leaf);
                        directory(&out)?;
                        install(&src, &out.join(name(&src)), Some(0o644))?;
                    }
                }
            }
        }
    }
    Ok(())
}

pub fn package(build: &Path, dest: &Path) -> Result<()> {
    let root = external::root()?;
    let build = fs::canonicalize(build).map_err(|e| at(build, e))?;
    let deps = std::env::var_os("DESTINY_NATIVE_DEPENDENCY_DIR")
        .filter(|p| !p.is_empty())
        .map_or_else(
            || build.join("vcpkg_installed/x64-linux-release"),
            PathBuf::from,
        );
    let exefile = deps.join("tools/carbon-exefile/exefile");
    if !build.join("_destiny.so").is_file()
        || !fs::metadata(&exefile).is_ok_and(|m| m.is_file() && m.permissions().mode() & 0o111 != 0)
    {
        return Err(fail(
            "build the Linux x64 Release target and its executable Carbon dependencies before packaging",
        ));
    }
    fs::create_dir_all(dest).map_err(|e| at(dest, e))?;
    let dest = fs::canonicalize(dest)?;
    if dest.starts_with(fs::canonicalize(&deps)?) || dest.starts_with(root.join("python/destiny")) {
        return Err(fail(
            "choose a package destination outside the runtime inputs",
        ));
    }
    for dir in [
        "bin",
        "lib",
        "licenses",
        "python",
        "tools",
        "tools/carbon-exefile",
    ] {
        directory(&dest.join(dir))?;
    }
    for (src, file, mode) in [
        (root.join("LICENSE.md"), "licenses/Destiny.md", 0o644),
        (
            root.join("services/native/destiny-native"),
            "bin/destiny-native",
            0o755,
        ),
        (
            root.join("services/native/driver.py"),
            "bin/driver.py",
            0o644,
        ),
        (exefile, "tools/carbon-exefile/exefile", 0o755),
        (build.join("_destiny.so"), "lib/_destiny.so", 0o755),
    ] {
        install(&src, &dest.join(file), Some(mode))?;
    }
    let extension = dest.join("lib/_destiny.so");
    external::run(
        "native-rpath",
        "patchelf",
        &[
            "--set-rpath",
            "$ORIGIN",
            extension
                .to_str()
                .ok_or_else(|| fail("patchelf requires a UTF-8 output path"))?,
        ],
    )?;
    libraries(&deps.join("lib"), &dest.join("lib"), false)?;
    libraries(&deps.join("bin"), &dest.join("bin"), true)?;
    copy_entry(
        &deps.join("lib/python3.12"),
        &dest.join("lib/python3.12"),
        &["test", "site-packages"],
    )?;
    copy_entry(&deps.join("bin/python"), &dest.join("bin/python"), &[])?;
    copy_entry(
        &root.join("python/destiny"),
        &dest.join("python/destiny"),
        &["test"],
    )?;
    notices(&build, &deps, &dest.join("licenses"))?;
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn copied_tree_preserves_symlinks_modes_and_root_only_exclusions_on_retry() -> Result<()> {
        let temp = external::private_tempdir("destiny-package-tree-")?;
        let temp = temp.path();
        let src = temp.join("input");
        let dest = temp.join("runtime");
        for sub in ["test", "site-packages", "pkg/test", "pkg/__pycache__"] {
            fs::create_dir_all(src.join(sub))?;
        }
        fs::write(src.join("pkg/test/fixture"), b"nested test data")?;
        fs::write(src.join("pkg/module.so.1"), b"library")?;
        fs::set_permissions(
            src.join("pkg/module.so.1"),
            fs::Permissions::from_mode(0o755),
        )?;
        symlink("module.so.1", src.join("pkg/module.so"))?;
        for _ in 0..2 {
            copy_entry(&src, &dest, &["test", "site-packages"])?;
            assert_eq!(
                fs::read_link(dest.join("pkg/module.so"))?,
                Path::new("module.so.1")
            );
            assert_eq!(
                fs::metadata(dest.join("pkg/module.so.1"))?
                    .permissions()
                    .mode()
                    & 0o777,
                0o755
            );
            assert!(dest.join("pkg/test/fixture").is_file());
            for omitted in ["test", "site-packages", "pkg/__pycache__"] {
                assert!(!dest.join(omitted).exists());
            }
        }
        Ok(())
    }
}
