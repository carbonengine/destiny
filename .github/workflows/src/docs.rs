//! Run each verification gate from the original C++ documentation workflow.
use crate::{Result, external, fail};
use std::env;

fn is_python312(executable: &str) -> bool {
    external::output(executable, &["--version"])
        .is_ok_and(|version| version.starts_with("Python 3.12."))
}

fn docs_python() -> Result<String> {
    let venv = external::root()?.join("build/ci/python312");
    let environment = venv
        .to_str()
        .ok_or_else(|| fail("documentation environment path must be UTF-8"))?;
    let python = venv.join("bin/python");
    let executable = python
        .to_str()
        .ok_or_else(|| fail("documentation interpreter path must be UTF-8"))?;
    let preferred = env::var("DESTINY_DOCS_PYTHON").ok();
    if let Some(chosen) = preferred.as_deref()
        && !is_python312(chosen)
    {
        return Err(fail(
            "DESTINY_DOCS_PYTHON must select a Python 3.12 interpreter",
        ));
    }
    if !python.is_file() || !is_python312(executable) || preferred.is_some() {
        let installed = preferred.as_deref().or_else(|| {
            ["python3.12", "python", "python3"]
                .into_iter()
                .find(|p| is_python312(p))
        });
        if let Some(base) = installed {
            external::run("docs-create-venv", base, &["-m", "venv", environment])?;
        } else {
            external::run(
                "docs-create-venv",
                "uv",
                &["venv", "--seed", "--python", "3.12", environment],
            )?;
        }
    }
    if !is_python312(executable) {
        return Err(fail(
            "documentation environment did not provide Python 3.12",
        ));
    }
    Ok(executable.to_owned())
}

pub fn full() -> Result<()> {
    let python = docs_python()?;
    external::run(
        "docs-pip",
        &python,
        &[
            "-m",
            "pip",
            "install",
            "--require-hashes",
            "-r",
            "destiny_docs/requirements.lock",
        ],
    )?;
    external::run("docs-doxygen", &python, &["-m", "destiny_docs.bootstrap"])?;
    external::run(
        "docs-tests",
        &python,
        &[
            "-m",
            "unittest",
            "discover",
            "-s",
            "destiny_docs/tests",
            "-v",
        ],
    )?;
    for (stage, action) in [
        ("docs-check", "check"),
        ("docs-build", "build"),
        ("docs-validate", "validate"),
    ] {
        external::run(stage, &python, &["-m", "destiny_docs", action])?;
    }
    Ok(())
}
