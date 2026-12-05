use crate::{Result, fail};

#[derive(Debug, Clone, Copy, Eq, PartialEq)]
pub enum Stage {
    Docs,
    Contract,
    Differential,
    Canary,
    VerifyCapture,
    PrePush,
    Cluster,
    Acceptance,
    Package,
}

pub fn parse(name: &str) -> Result<Stage> {
    match name {
        "docs" => Ok(Stage::Docs),
        "contract" => Ok(Stage::Contract),
        "differential" => Ok(Stage::Differential),
        "canary" => Ok(Stage::Canary),
        "verify-capture" => Ok(Stage::VerifyCapture),
        "prepush" => Ok(Stage::PrePush),
        "cluster" => Ok(Stage::Cluster),
        "acceptance" => Ok(Stage::Acceptance),
        "package" => Ok(Stage::Package),
        _ => Err(fail(format!("unknown Rust CI stage: {name}"))),
    }
}

/// The deliberate faulty candidate must fail, write no success artifact,
/// and identify the expected physics discrepancy.
pub fn expect_divergence(
    code: i32,
    unexpected_artifact: bool,
    diagnostic_present: bool,
) -> Result<()> {
    if code != 1 || unexpected_artifact || !diagnostic_present {
        return Err(fail(format!(
            "negative control invalid: exit={code}, unexpected_artifact={unexpected_artifact}, diagnostic_present={diagnostic_present}"
        )));
    }
    Ok(())
}
