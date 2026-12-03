use destiny_workflows::{Result, fail};
fn main() {
    destiny_workflows::run_main((|| -> Result<()> {
        let mut args = std::env::args().skip(1);
        let namespace = args
            .next()
            .ok_or_else(|| fail("usage: ci-acceptance <namespace> <image> <report> [case ...]"))?;
        if namespace == "--in-pod" {
            let name = args.next().ok_or_else(|| fail("missing in-Pod case"))?;
            let report = args.next().ok_or_else(|| fail("missing in-Pod report"))?;
            if args.next().is_some() {
                return Err(fail("unexpected in-Pod arguments"));
            }
            return destiny_workflows::acceptance::in_pod(&name, &report);
        }
        let image = args.next().ok_or_else(|| fail("missing image"))?;
        let report = args.next().ok_or_else(|| fail("missing report"))?;
        destiny_workflows::acceptance::run(
            &namespace,
            &image,
            &report,
            &args.collect::<Vec<_>>(),
            None,
        )
    })());
}
