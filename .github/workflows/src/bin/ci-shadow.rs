use destiny_workflows::{Result, fail, stage};

fn main() {
    destiny_workflows::run_main(start());
}
fn start() -> Result<()> {
    let _ = destiny_workflows::external::root()?;
    destiny_workflows::provenance::verify_all()?;
    let mut args = std::env::args().skip(1);
    let stage = args
        .next()
        .ok_or_else(|| fail("expected a ci-shadow stage"))?;
    if args.next().is_some() {
        return Err(fail("unexpected ci-shadow argument"));
    }
    match stage::parse(&stage)? {
        stage::Stage::Contract => destiny_workflows::shadow::contract(),
        stage::Stage::Differential => destiny_workflows::shadow::differential(),
        stage::Stage::Canary => destiny_workflows::canary::deploy(),
        stage::Stage::VerifyCapture => destiny_workflows::github::verify_capture_origin(),
        stage::Stage::PrePush => destiny_workflows::shadow::prepush(),
        _ => Err(fail(format!("invalid ci-shadow stage: {stage}"))),
    }
}
