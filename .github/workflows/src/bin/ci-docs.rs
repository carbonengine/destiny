use destiny_workflows::{Result, docs, fail, provenance};

fn docs() -> Result<()> {
    if std::env::args_os().len() != 1 {
        return Err(fail("usage: ci-docs"));
    }
    provenance::verify_all()?;
    docs::full()
}

fn main() {
    destiny_workflows::run_main(docs());
}
