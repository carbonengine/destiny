use destiny_workflows::{Result, cluster, fail};
use std::path::Path;

fn main() {
    destiny_workflows::run_main((|| -> Result<()> {
        let args: Vec<_> = std::env::args().skip(1).collect();
        match args.as_slice() {
            [image, report] => cluster::smoke(image, report),
            [flag, kubeconfig, namespace, image, report] if flag == "--installed" => {
                cluster::probe(Path::new(kubeconfig), namespace, image, report)
            }
            _ => Err(fail(
                "usage: ci-cluster <expected-image-id> <report> | ci-cluster --installed <kubeconfig> <disposable-namespace> <image> <report>",
            )),
        }
    })());
}
