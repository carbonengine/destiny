//! Ephemeral Kind/Agones cluster tests; no shell, jq, or Python provisioning script.
use crate::{Result, acceptance, external, fail};
use serde_json::{Value, json};
use sha2::{Digest, Sha256};
use std::{
    fs::{self, File},
    io::{Read, Write},
    os::unix::fs::{OpenOptionsExt, PermissionsExt},
    path::{Path, PathBuf},
    process::Command,
    thread,
    time::{Duration, Instant},
};

const NAMESPACE: &str = "destiny-shadow";
const KIND_IMAGE: &str =
    "kindest/node:v1.34.3@sha256:08497ee19eace7b4b5348db5c6a1591d7752b164530a36f855cb0f2bdcbadd48";

struct ClusterGuard {
    name: String,
    kind: PathBuf,
    kubeconfig: PathBuf,
    armed: bool,
    succeeded: bool,
}
impl ClusterGuard {
    fn kind(&self, args: &[&str], timeout: Duration) -> Result<()> {
        checked(
            Command::new(&self.kind)
                .env("KIND_EXPERIMENTAL_PROVIDER", "docker")
                .env("KUBECONFIG", &self.kubeconfig)
                .args(args),
            timeout,
            "kind",
        )
    }

    fn delete(&mut self) -> Result<()> {
        if self.armed {
            self.kind(
                &["delete", "cluster", "--name", &self.name],
                Duration::from_secs(90),
            )?;
            self.armed = false;
        }
        Ok(())
    }
}
impl Drop for ClusterGuard {
    fn drop(&mut self) {
        if !self.succeeded && self.kubeconfig.exists() {
            for (index, args) in [
                vec![
                    "--kubeconfig",
                    self.kubeconfig.to_str().unwrap_or(""),
                    "-n",
                    NAMESPACE,
                    "get",
                    "pods,pvc,gameservers.agones.dev",
                ],
                vec![
                    "--kubeconfig",
                    self.kubeconfig.to_str().unwrap_or(""),
                    "-n",
                    NAMESPACE,
                    "get",
                    "events",
                    "--sort-by=.lastTimestamp",
                ],
                vec![
                    "--kubeconfig",
                    self.kubeconfig.to_str().unwrap_or(""),
                    "-n",
                    "agones-system",
                    "get",
                    "pods",
                ],
            ]
            .into_iter()
            .enumerate()
            {
                let mut bounded = vec!["--request-timeout=8s"];
                bounded.extend(args);
                let _ = external::run_timeout(
                    &format!("cluster-diagnostics-{index}"),
                    "kubectl",
                    &bounded,
                    Duration::from_secs(12),
                );
            }
        }
        if let Err(error) = self.delete() {
            eprintln!("Could not remove Kind cluster {}: {error}", self.name);
        }
    }
}

fn checked(command: &mut Command, timeout: Duration, label: &str) -> Result<()> {
    let status = external::command_status(command, timeout)?;
    if status.success() {
        Ok(())
    } else {
        Err(fail(format!("{label} exited with {status}")))
    }
}

fn write_secret(path: &Path, data: &[u8]) -> Result<()> {
    fs::OpenOptions::new()
        .write(true)
        .create_new(true)
        .mode(0o600)
        .open(path)?
        .write_all(data)?;
    Ok(())
}
fn verify_sha256(path: &Path, expected: &str) -> Result<()> {
    let mut file = File::open(path)?;
    let mut hash = Sha256::new();
    let mut chunk = [0u8; 64 * 1024];
    loop {
        let n = file.read(&mut chunk)?;
        if n == 0 {
            break;
        }
        hash.update(&chunk[..n]);
    }
    let actual = format!("{:x}", hash.finalize());
    if actual != expected {
        return Err(fail(format!("SHA256 mismatch for {}", path.display())));
    }
    Ok(())
}

fn download(path: &Path, url: &str, digest: &str, label: &str) -> Result<()> {
    external::run(
        label,
        "curl",
        &[
            "--proto",
            "=https",
            "--fail",
            "--location",
            "--silent",
            "--show-error",
            "--retry",
            "3",
            "--max-time",
            "120",
            "--output",
            &path.to_string_lossy(),
            url,
        ],
    )?;
    verify_sha256(path, digest)
}

fn random_bytes<const N: usize>() -> Result<[u8; N]> {
    let mut buffer = [0u8; N];
    File::open("/dev/urandom")?.read_exact(&mut buffer)?;
    Ok(buffer)
}
fn hex(bytes: &[u8]) -> String {
    bytes.iter().map(|b| format!("{b:02x}")).collect()
}
pub(crate) fn uuid() -> Result<String> {
    let mut b = random_bytes::<16>()?;
    b[6] = (b[6] & 0x0f) | 0x40;
    b[8] = (b[8] & 0x3f) | 0x80;
    let x = hex(&b);
    Ok(format!(
        "{}-{}-{}-{}-{}",
        &x[0..8],
        &x[8..12],
        &x[12..16],
        &x[16..20],
        &x[20..32]
    ))
}

fn kube_output(kubeconfig: &Path, namespace: &str, arguments: &[&str]) -> Result<String> {
    let mut args = vec![
        "--kubeconfig",
        kubeconfig
            .to_str()
            .ok_or_else(|| fail("non-UTF8 kubeconfig"))?,
        "-n",
        namespace,
    ];
    args.extend(arguments.iter().copied());
    external::output("kubectl", &args)
}
fn kube_run(label: &str, config: &Path, namespace: &str, arguments: &[&str]) -> Result<()> {
    let mut args = vec![
        "--kubeconfig",
        config.to_str().ok_or_else(|| fail("non-UTF8 kubeconfig"))?,
        "-n",
        namespace,
    ];
    args.extend_from_slice(arguments);
    external::run(label, "kubectl", &args)
}

pub fn smoke(expected_image_id: &str, report: &str) -> Result<()> {
    clear_reports(report)?;
    if fs::metadata("services/tests/cluster_smoke.py")?.len() == 0 {
        return Err(fail("cluster_smoke.py absent"));
    }
    if external::docker_id("destiny-services:ci")? != expected_image_id {
        return Err(fail("tested image ID changed"));
    }
    let workspace = external::private_tempdir("destiny-ci-")?;
    let scratch = workspace.path();
    let kind = scratch.join("kind");
    let kubeconfig = scratch.join("kubeconfig");
    let cluster = format!("destiny-ci-{}", hex(&random_bytes::<8>()?));
    let mut guard = ClusterGuard {
        name: cluster.clone(),
        kind: kind.clone(),
        kubeconfig: kubeconfig.clone(),
        armed: false,
        succeeded: false,
    };
    download(
        &kind,
        "https://kind.sigs.k8s.io/dl/v0.31.0/kind-linux-amd64",
        "eb244cbafcc157dff60cf68693c14c9a75c4e6e6fedaf9cd71c58117cb93e3fa",
        "kind-download",
    )?;
    fs::set_permissions(&kind, fs::Permissions::from_mode(0o700))?;
    download(
        &scratch.join("helm.tgz"),
        "https://get.helm.sh/helm-v3.19.0-linux-amd64.tar.gz",
        "a7f81ce08007091b86d8bd696eb4d86b8d0f2e1b9f6c714be62f82f96a594496",
        "helm-download",
    )?;
    download(
        &scratch.join("agones.tgz"),
        "https://codeload.github.com/agones-dev/agones/tar.gz/refs/tags/v1.62.0",
        "7a8e773f0675f6e33de69dacf3a58246df4ede3f0e2684677261dbc388b751a1",
        "agones-download",
    )?;
    external::run(
        "helm-unpack",
        "tar",
        &[
            "-xzf",
            &scratch.join("helm.tgz").to_string_lossy(),
            "-C",
            &scratch.to_string_lossy(),
            "linux-amd64/helm",
        ],
    )?;
    external::run(
        "agones-unpack",
        "tar",
        &[
            "-xzf",
            &scratch.join("agones.tgz").to_string_lossy(),
            "-C",
            &scratch.to_string_lossy(),
            "agones-1.62.0/install/helm/agones",
        ],
    )?;
    guard.armed = true;
    guard.kind(
        &[
            "create",
            "cluster",
            "--name",
            &cluster,
            "--image",
            KIND_IMAGE,
            "--kubeconfig",
            &kubeconfig.to_string_lossy(),
            "--wait",
            "120s",
        ],
        Duration::from_secs(300),
    )?;
    guard.kind(
        &[
            "load",
            "docker-image",
            "--name",
            &cluster,
            "destiny-services:ci",
        ],
        Duration::from_secs(300),
    )?;
    let node = format!("{cluster}-control-plane");
    let imported: Value = serde_json::from_str(&external::output(
        "docker",
        &[
            "exec",
            &node,
            "crictl",
            "inspecti",
            "docker.io/library/destiny-services:ci",
        ],
    )?)?;
    if imported["status"]["id"].as_str() != Some(expected_image_id) {
        return Err(fail(
            "Kind imported a different image from the tested candidate",
        ));
    }
    external::run(
        "kind-node-image",
        "docker",
        &[
            "exec",
            &node,
            "ctr",
            "--namespace",
            "k8s.io",
            "images",
            "tag",
            "docker.io/library/destiny-services:ci",
            "docker.io/library/destiny-services:local",
        ],
    )?;
    kube_run(
        "namespace-create",
        &kubeconfig,
        NAMESPACE,
        &["apply", "-f", "deploy/overlays/shadow/namespace.yaml"],
    )?;
    checked(
        Command::new(scratch.join("linux-amd64/helm"))
            .env("HELM_CONFIG_HOME", scratch.join("helm-config"))
            .env("HELM_CACHE_HOME", scratch.join("helm-cache"))
            .env("HELM_DATA_HOME", scratch.join("helm-data"))
            .args([
                "install",
                "agones",
                &scratch
                    .join("agones-1.62.0/install/helm/agones")
                    .to_string_lossy(),
                "--kubeconfig",
                &kubeconfig.to_string_lossy(),
                "--namespace",
                "agones-system",
                "--create-namespace",
                "--wait",
                "--timeout",
                "5m",
                "--set",
                "gameservers.namespaces={destiny-shadow}",
                "--set",
                "agones.controller.replicas=1,agones.extensions.replicas=1",
                "--set",
                "agones.ping.install=false,agones.allocator.install=false",
            ]),
        Duration::from_secs(330),
        "helm install",
    )?;
    external::run(
        "agones-api",
        "kubectl",
        &[
            "--kubeconfig",
            &kubeconfig.to_string_lossy(),
            "wait",
            "--for=condition=Available",
            "apiservice/v1.allocation.agones.dev",
            "--timeout=90s",
        ],
    )?;

    let password = hex(&random_bytes::<32>()?);
    let roles = [
        ("gameplay", vec!["place", "resolve", "command"]),
        ("gameplay2", vec!["place", "resolve", "command"]),
        ("resolver", vec!["resolve"]),
        ("scheduler", vec!["relocate", "retire"]),
        ("replicator", vec!["watch_all"]),
        ("gateway", vec!["resolve", "watch_view"]),
    ];
    let creds: Vec<Value> = roles
        .into_iter()
        .map(|(principal, capabilities)| -> Result<Value> {
            Ok(
                json!({"principal":principal, "authorization":hex(&random_bytes::<32>()?),
            "application_instance_uuid":uuid()?, "capabilities":capabilities}),
            )
        })
        .collect::<Result<_>>()?;
    write_secret(&scratch.join("password"), password.as_bytes())?;
    write_secret(
        &scratch.join("database-url"),
        format!("postgres://destiny:{password}@destiny-postgres:5432/destiny").as_bytes(),
    )?;
    write_secret(
        &scratch.join("credentials.json"),
        &serde_json::to_vec(&creds)?,
    )?;
    kube_run(
        "cluster-secrets",
        &kubeconfig,
        NAMESPACE,
        &[
            "create",
            "secret",
            "generic",
            "destiny-secrets",
            &format!(
                "--from-file=POSTGRES_PASSWORD={}",
                scratch.join("password").display()
            ),
            &format!(
                "--from-file=DATABASE_URL={}",
                scratch.join("database-url").display()
            ),
            &format!(
                "--from-file=credentials.json={}",
                scratch.join("credentials.json").display()
            ),
        ],
    )?;
    let overlay = kube_output(
        &kubeconfig,
        NAMESPACE,
        &["kustomize", "deploy/overlays/shadow"],
    )?;
    let overlay_path = scratch.join("overlay.yaml");
    external::write_file(&overlay_path, overlay)?;
    kube_run(
        "cluster-dryrun",
        &kubeconfig,
        NAMESPACE,
        &[
            "apply",
            "--server-side",
            "--dry-run=server",
            "-f",
            &overlay_path.to_string_lossy(),
        ],
    )?;
    kube_run(
        "cluster-apply",
        &kubeconfig,
        NAMESPACE,
        &[
            "apply",
            "--server-side",
            "-f",
            &overlay_path.to_string_lossy(),
        ],
    )?;
    kube_run(
        "cluster-postgres",
        &kubeconfig,
        NAMESPACE,
        &[
            "rollout",
            "status",
            "statefulset/destiny-postgres",
            "--timeout=240s",
        ],
    )?;
    kube_run(
        "cluster-pvc",
        &kubeconfig,
        NAMESPACE,
        &[
            "wait",
            "--for=jsonpath={.status.phase}=Bound",
            "pvc/postgres-data-destiny-postgres-0",
            "--timeout=30s",
        ],
    )?;
    kube_run(
        "cluster-matchmaker",
        &kubeconfig,
        NAMESPACE,
        &[
            "rollout",
            "status",
            "deployment/destiny-matchmaker",
            "--timeout=240s",
        ],
    )?;
    kube_run(
        "cluster-replication",
        &kubeconfig,
        NAMESPACE,
        &[
            "rollout",
            "status",
            "deployment/destiny-replication",
            "--timeout=240s",
        ],
    )?;
    probe(&kubeconfig, NAMESPACE, "destiny-services:local", report)?;
    guard.succeeded = true;
    guard.delete()
}

fn serving_report(report: &str) -> PathBuf {
    Path::new(report).with_file_name("e2e-serving-v1.json")
}

fn clear_reports(report: &str) -> Result<()> {
    if report.is_empty() || Path::new(report).file_name().is_none() {
        return Err(fail("a smoke report filename is required"));
    }
    let serving = serving_report(report);
    if serving == Path::new(report) {
        return Err(fail(
            "cluster smoke and acceptance need distinct report paths",
        ));
    }
    acceptance::clear_report(Path::new(report))?;
    acceptance::clear_report(&serving)
}

struct SmokeJob<'a> {
    config: &'a Path,
    namespace: &'a str,
    job: String,
    map: String,
    done: bool,
}

impl SmokeJob<'_> {
    fn delete(&mut self) -> Result<()> {
        kube_output(
            self.config,
            self.namespace,
            &[
                "--request-timeout=10s",
                "delete",
                &self.job,
                &self.map,
                "--ignore-not-found",
                "--wait=false",
            ],
        )?;
        self.done = true;
        Ok(())
    }
}
impl Drop for SmokeJob<'_> {
    fn drop(&mut self) {
        if !self.done {
            let _ = kube_run(
                "cluster-smoke-diagnostics",
                self.config,
                self.namespace,
                &["--request-timeout=8s", "logs", &self.job, "--tail=200"],
            );
            if let Err(error) = self.delete() {
                eprintln!(
                    "Could not clean up {} in {}: {error}",
                    self.job, self.namespace
                );
            }
        }
    }
}

fn job_result(data: &Value) -> Option<&'static str> {
    let conditions = data["status"]["conditions"].as_array()?;
    ["Failed", "Complete"].into_iter().find(|state| {
        conditions
            .iter()
            .any(|entry| entry["status"] == "True" && entry["type"].as_str() == Some(state))
    })
}

/// Run the same in-cluster workloads on an explicitly selected, disposable installation.
pub fn probe(kubeconfig: &Path, namespace: &str, image: &str, report: &str) -> Result<()> {
    clear_reports(report)?;
    if namespace.is_empty() || image.is_empty() || !kubeconfig.is_file() {
        return Err(fail(
            "supply a kubeconfig file, disposable namespace and tested image",
        ));
    }
    for (resource, role, containers) in [
        (
            "deployment/destiny-matchmaker",
            "matchmaker",
            "/spec/template/spec/containers",
        ),
        (
            "deployment/destiny-replication",
            "replication",
            "/spec/template/spec/containers",
        ),
        (
            "fleet.agones.dev/destiny-simulation",
            "simulation",
            "/spec/template/spec/template/spec/containers",
        ),
    ] {
        let resource: Value = serde_json::from_str(&kube_output(
            kubeconfig,
            namespace,
            &["get", resource, "-o", "json"],
        )?)?;
        if !resource
            .pointer(containers)
            .and_then(Value::as_array)
            .is_some_and(|items| {
                items
                    .iter()
                    .any(|c| c["name"] == role && c["image"] == image)
            })
        {
            return Err(fail(format!(
                "{role} in {namespace} is not using the selected image"
            )));
        }
    }
    let deadline = Instant::now() + Duration::from_secs(240);
    loop {
        let fleet: Value = serde_json::from_str(&kube_output(
            kubeconfig,
            namespace,
            &[
                "get",
                "fleet.agones.dev",
                "destiny-simulation",
                "-o",
                "json",
            ],
        )?)?;
        if fleet["status"]["readyReplicas"].as_i64().unwrap_or(0) >= 3 {
            break;
        }
        if Instant::now() >= deadline {
            return Err(fail("Agones fleet lacks 3 Ready GameServers"));
        }
        thread::sleep(Duration::from_secs(3));
    }
    let scratch = external::private_tempdir("destiny-role-smoke-")?;
    let name = format!("destiny-role-smoke-{}", hex(&random_bytes::<8>()?));
    // Unlike set image, a local JSON patch prints the Job even when the image is unchanged.
    let image_patch = json!([
        {"op": "test", "path": "/spec/template/spec/containers/0/name", "value": "smoke"},
        {"op": "replace", "path": "/spec/template/spec/containers/0/image", "value": image},
    ])
    .to_string();
    let mut baseline: Value = serde_json::from_str(&kube_output(
        kubeconfig,
        namespace,
        &[
            "patch",
            "--local",
            "--type=json",
            "-f",
            "shadow/ci/cluster-smoke.yaml",
            "--patch",
            &image_patch,
            "-o",
            "json",
        ],
    )?)?;
    baseline["metadata"]["name"] = json!(name);
    let volumes = baseline
        .pointer_mut("/spec/template/spec/volumes")
        .and_then(Value::as_array_mut)
        .ok_or_else(|| fail("cluster smoke template has no volumes"))?;
    let source = volumes
        .iter_mut()
        .find(|v| v["name"] == "test" && v["configMap"].is_object())
        .ok_or_else(|| fail("cluster smoke template has no test ConfigMap"))?;
    source["configMap"]["name"] = json!(name);
    let manifest = scratch.path().join("smoke.json");
    fs::write(&manifest, serde_json::to_vec(&baseline)?)?;
    let mut guard = SmokeJob {
        config: kubeconfig,
        namespace,
        job: format!("job/{name}"),
        map: format!("configmap/{name}"),
        done: false,
    };
    kube_run(
        "cluster-smoke-config",
        kubeconfig,
        namespace,
        &[
            "create",
            "configmap",
            &name,
            "--from-file=services/tests/cluster_smoke.py",
        ],
    )?;
    kube_run(
        "cluster-smoke-job",
        kubeconfig,
        namespace,
        &["create", "-f", &manifest.to_string_lossy()],
    )?;
    let deadline = Instant::now() + Duration::from_secs(390);
    loop {
        let data: Value = serde_json::from_str(&kube_output(
            kubeconfig,
            namespace,
            &["get", &guard.job, "-o", "json"],
        )?)?;
        match job_result(&data) {
            Some("Complete") => {
                let log = kube_output(kubeconfig, namespace, &["logs", &guard.job])?;
                println!("{log}");
                if !log
                    .lines()
                    .any(|line| line.starts_with("PASS: Blue gRPC and HTTP clients,"))
                {
                    return Err(fail("cluster smoke lacked required PASS evidence"));
                }
                acceptance::publish(Path::new(report), log.as_bytes())?;
                guard.delete()?;
                let target = serving_report(report);
                acceptance::run(
                    namespace,
                    image,
                    &target.to_string_lossy(),
                    &[],
                    Some(kubeconfig),
                )?;
                return Ok(());
            }
            Some("Failed") => return Err(fail("in-cluster smoke Job failed")),
            _ => {}
        }
        if Instant::now() >= deadline {
            return Err(fail("cluster smoke Job timed out"));
        }
        thread::sleep(Duration::from_secs(3));
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn failed_jobs_take_precedence_over_a_completion_condition() {
        let completed = json!({"type":"Complete","status":"True"});
        let failed = json!({"type":"Failed","status":"True"});
        assert_eq!(
            job_result(&json!({"status":{"conditions":[completed,failed]}})),
            Some("Failed")
        );
        assert_eq!(
            job_result(&json!({"status":{"conditions":[completed]}})),
            Some("Complete")
        );
        assert_eq!(
            job_result(&json!({"status":{"conditions":[{"type":"Complete","status":"False"}]}})),
            None
        );
    }

    #[test]
    fn failed_attempts_remove_stale_reports_before_provisioning() {
        let dir = tempfile::tempdir().unwrap();
        let log = dir.path().join("cluster-smoke.txt");
        let target = log.to_str().unwrap();
        fs::write(&log, "previous success").unwrap();
        fs::write(serving_report(target), "{}").unwrap();
        clear_reports(target).unwrap();
        assert!(!log.exists() && !serving_report(target).exists());
        assert!(clear_reports(serving_report(target).to_str().unwrap()).is_err());
    }
}
