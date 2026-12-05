use std::path::Path;

fn main() {
    let mut args = std::env::args_os().skip(1);
    let (Some(build), Some(destination), None) = (args.next(), args.next(), args.next()) else {
        eprintln!("usage: ci-package <cmake-build-dir> <destination>");
        std::process::exit(2);
    };
    destiny_workflows::run_main(destiny_workflows::native_package::package(
        Path::new(&build),
        Path::new(&destination),
    ));
}
