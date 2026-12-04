//! Verify the complete inventory of files used to build the checked-in launchers.
use crate::{Result, external, fail};
use serde_json::Value;
use sha2::{Digest, Sha256};
use std::{
    collections::BTreeSet,
    fs,
    path::{Path, PathBuf},
};

pub const BINARIES: [&str; 5] = [
    "ci-acceptance",
    "ci-cluster",
    "ci-docs",
    "ci-package",
    "ci-shadow",
];
pub const DIRECTORY: &str = ".github/workflows/target/x86_64-unknown-linux-musl/release";
const CRATE: &str = ".github/workflows";

fn sha(path: &Path) -> Result<String> {
    if !path.symlink_metadata()?.file_type().is_file() {
        return Err(fail(format!("expected a regular file: {}", path.display())));
    }
    let mut hash = Sha256::new();
    std::io::copy(&mut fs::File::open(path)?, &mut hash)?;
    Ok(format!("{:x}", hash.finalize()))
}

fn sources(root: &Path) -> Result<BTreeSet<String>> {
    let mut paths = Vec::new();
    for dirname in ["src", "tests"] {
        let mut pending = vec![root.join(CRATE).join(dirname)];
        while let Some(dir) = pending.pop() {
            for entry in fs::read_dir(dir)? {
                let entry = entry?;
                let kind = entry.file_type()?;
                if kind.is_symlink() {
                    return Err(fail("workflow sources must be regular files"));
                }
                if kind.is_dir() {
                    pending.push(entry.path());
                } else if kind.is_file() {
                    paths.push(entry.path());
                }
            }
        }
    }
    for name in ["Cargo.toml", "Cargo.lock", "rust-toolchain.toml"] {
        paths.push(root.join(CRATE).join(name));
    }
    let build_script = root.join(CRATE).join("build.rs");
    if build_script.exists() {
        paths.push(build_script);
    }
    paths.push(root.join("tools/Install-RustWorkflows.ps1"));
    paths
        .into_iter()
        .map(|p| {
            Ok(p.strip_prefix(root)?
                .to_str()
                .ok_or_else(|| fail("non-UTF8 workflow source path"))?
                .to_owned())
        })
        .collect()
}

fn verify_inventory(
    root: &Path,
    expected: &BTreeSet<String>,
    value: &Value,
    directory: &Path,
) -> Result<()> {
    let hashes = value
        .as_object()
        .ok_or_else(|| fail("expected a SHA-256 inventory"))?;
    if hashes.keys().cloned().collect::<BTreeSet<_>>() != *expected {
        return Err(fail(format!(
            "provenance inventory is incomplete or contains extra files in {}",
            directory.display()
        )));
    }
    for name in expected {
        let relative = directory.join(name);
        if Some(sha(&root.join(&relative))?.as_str()) != hashes[name].as_str() {
            return Err(fail(format!(
                "workflow SHA-256 mismatch: {}",
                relative.display()
            )));
        }
    }
    Ok(())
}

pub fn verify(root: &Path) -> Result<()> {
    let provenance = external::read_json(root.join(CRATE).join("binary-provenance.json"))?;
    if provenance["target"] != "x86_64-unknown-linux-musl" {
        return Err(fail("unexpected CI executable target"));
    }
    verify_inventory(
        root,
        &sources(root)?,
        &provenance["source"],
        &PathBuf::new(),
    )?;
    verify_inventory(
        root,
        &BINARIES.into_iter().map(String::from).collect(),
        &provenance["executables"],
        Path::new(DIRECTORY),
    )
}

/// Temporarily bypass checked-in Rust binary/source inventory verification in migration CI.
pub fn verify_all() -> Result<()> {
    if std::env::var("DESTINY_SUSPEND_HASH_PROVENANCE").as_deref() == Ok("true") {
        return Ok(());
    }
    verify(&external::root()?)
}
