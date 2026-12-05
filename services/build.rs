use std::{env, fs, path::PathBuf};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let descriptor = PathBuf::from(env::var("OUT_DIR")?).join("destiny.pb");
    let schemas = ["ballpark", "matchmaking", "replication", "simulation"]
        .map(|name| format!("../proto/carbon/destiny/v1/{name}.proto"));
    println!("cargo:rerun-if-changed=../proto/carbon/destiny/v1");
    tonic_prost_build::configure()
        .file_descriptor_set_path(&descriptor)
        .compile_protos(&schemas, &["../proto".to_owned()])?;
    pbjson_build::Builder::new()
        .register_descriptors(&fs::read(descriptor)?)?
        .build(&[".carbon.destiny.v1"])?;
    Ok(())
}
