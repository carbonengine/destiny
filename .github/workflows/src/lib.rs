//! Destiny CI/CD orchestration. The GitHub Actions shell launches these ELF executables;
//! no stage invokes a command interpreter. All external programs are spawned with argv.

pub mod acceptance;
pub mod canary;
pub mod cluster;
pub mod docs;
pub mod external;
pub mod github;
pub mod native_package;
pub mod provenance;
pub mod shadow;
pub mod stage;

pub type Error = Box<dyn std::error::Error + Send + Sync>;
pub type Result<T> = std::result::Result<T, Error>;

pub fn fail(message: impl Into<String>) -> Error {
    std::io::Error::other(message.into()).into()
}

pub fn run_main(result: Result<()>) {
    if let Err(e) = result {
        eprintln!("::error::{e}");
        std::process::exit(1);
    }
}
