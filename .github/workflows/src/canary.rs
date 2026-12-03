//! Fail-closed promotion: approve input -> verify capture -> inspect binary image -> publish digest -> rollout.
use crate::{Result, external, fail, github};
use serde_json::{Value, json};
use sha2::{Digest, Sha256};
use std::{
    env,
    fs::{self, File},
    io::Read,
    os::{
        fd::OwnedFd,
        unix::{fs::OpenOptionsExt, net::UnixStream},
    },
    path::Path,
    process::Command,
    thread,
    time::{Duration, Instant},
};

fn file_hash(path: &Path) -> Result<String> {
    let mut hasher = Sha256::new();
    let mut file = File::open(path)?;
    let mut buffer = [0u8; 65536];
    loop {
        let n = file.read(&mut buffer)?;
        if n == 0 {
            break;
        }
        hasher.update(&buffer[..n]);
    }
    Ok(format!("{:x}", hasher.finalize()))
}

fn require_promotion() -> Result<()> {
    if !github::is_promotion() {
        return Err(fail("canary requires an explicit promotion request"));
    }
    github::validate_promotion()
}

fn is_sha256(value: &str) -> bool {
    value.len() == 64
        && value
            .bytes()
            .all(|c| c.is_ascii_digit() || (b'a'..=b'f').contains(&c))
}

fn is_image_digest(value: &str) -> bool {
    value.strip_prefix("sha256:").is_some_and(is_sha256)
}

fn promotion_identity() -> Result<Value> {
    Ok(json!({
        "repository": env::var("GITHUB_REPOSITORY")?,
        "revision": env::var("GITHUB_SHA")?,
        "workflow_run_id": env::var("GITHUB_RUN_ID")?,
        "capture_run_id": env::var("CAPTURE_RUN_ID")?,
    }))
}

fn archive_pipeline(
    mut producer: Command,
    mut compressor: Command,
    path: &Path,
    timeout: Duration,
) -> Result<()> {
    let dir = path
        .parent()
        .ok_or_else(|| fail("missing archive directory"))?;
    let pending = tempfile::NamedTempFile::new_in(dir)?;
    let output = pending.reopen()?;
    let (writer, reader) = UnixStream::pair()?;
    let (saved, compressed) = thread::scope(|scope| {
        let save = scope.spawn(move || {
            producer.stdout(OwnedFd::from(writer));
            external::command_status(&mut producer, timeout)
        });
        // Closing the reader on a compression failure lets a blocked producer exit.
        let compressed = (move || {
            compressor.stdin(OwnedFd::from(reader)).stdout(output);
            external::command_status(&mut compressor, timeout)
        })();
        (save.join(), compressed)
    });
    let saved = saved.map_err(|_| fail("image archive producer panicked"))??;
    let compressed = compressed?;
    if !saved.success() || !compressed.success() {
        return Err(fail(format!(
            "image archive failed: producer={saved}, compression={compressed}"
        )));
    }
    pending.persist_noclobber(path)?;
    Ok(())
}

fn gzip_docker_image(path: &Path) -> Result<()> {
    let mut docker = Command::new("docker");
    docker.args(["image", "save", "destiny-services:ci"]);
    let mut gzip = Command::new("gzip");
    gzip.args(["-1", "-n"]);
    archive_pipeline(docker, gzip, path, Duration::from_secs(600))
}

pub fn prepare_approved_capture(endpoint: &str, image_id: &str) -> Result<()> {
    require_promotion()?;
    let run = promotion_identity()?;
    let approved = Path::new("build/approved-capture/live.ndjson");
    if !approved.is_file() {
        return Err(fail("approved live capture artifact absent"));
    }
    let digest = env::var("CAPTURE_SHA256")?;
    if file_hash(approved)? != digest {
        return Err(fail("approved live capture digest differs"));
    }
    external::run(
        "promotion-replay",
        "python",
        &[
            "-m",
            "shadow",
            "replay",
            &approved.to_string_lossy(),
            "--require-source",
            "live",
            "--capture-sha256",
            &digest,
            "--candidate-http",
            endpoint,
            "--candidate-identity",
            image_id,
            "--repeat",
            "3",
            "--timeout",
            "20",
            "--report",
            "build/shadow/promotion-v1.json",
        ],
    )?;
    let report_path = Path::new("build/shadow/promotion-v1.json");
    let mut report = external::read_json(report_path)?;
    approve_report(&report, image_id, &digest)?;
    if external::docker_id("destiny-services:ci")? != image_id {
        return Err(fail(
            "candidate tag no longer names the image used for comparison",
        ));
    }
    gzip_docker_image(Path::new("build/shadow/candidate.tar.gz"))?;
    report["workflow"] = run;
    external::write_file(report_path, serde_json::to_vec_pretty(&report)?)
}

fn approve_report(report: &Value, image_id: &str, digest: &str) -> Result<()> {
    if !is_image_digest(image_id)
        || !is_sha256(digest)
        || report["version"] != 1
        || report["result"] != "pass"
        || report["runs"].as_u64().unwrap_or(0) < 3
        || report["capture"]["source"] != "live"
        || report["candidate_identity"] != image_id
        || report["capture_sha256"] != digest
    {
        return Err(fail(
            "promotion report failed identity/capture/three-replay verification",
        ));
    }
    Ok(())
}

fn pushed_digest(output: &str, tag: &str) -> Result<String> {
    let prefix = format!("{tag}: digest: ");
    let mut selected = None;
    for summary in output
        .lines()
        .filter_map(|line| line.trim().strip_prefix(&prefix))
    {
        let (digest, size) = summary
            .split_once(" size: ")
            .ok_or_else(|| fail("malformed push summary"))?;
        if !is_image_digest(digest) || !size.parse::<u64>().is_ok_and(|bytes| bytes > 0) {
            return Err(fail("invalid digest or size returned by push"));
        }
        if selected.is_some_and(|prior| prior != digest) {
            return Err(fail("push reported conflicting registry digests"));
        }
        selected = Some(digest);
    }
    selected
        .map(str::to_string)
        .ok_or_else(|| fail("push did not report this tag's digest"))
}

fn verified_platform_digest(
    manifest: &Value,
    pushed: &str,
    image_id: &str,
    mut child: impl FnMut(&str) -> Result<Value>,
) -> Result<String> {
    if manifest["schemaVersion"] != 2 || !is_image_digest(pushed) || !is_image_digest(image_id) {
        return Err(fail("invalid registry manifest or compared image identity"));
    }
    let (digest, resolved) = if let Some(entries) = manifest["manifests"].as_array() {
        let mut platforms = entries.iter().filter(|entry| {
            entry["platform"]["os"] == "linux" && entry["platform"]["architecture"] == "amd64"
        });
        let entry = platforms
            .next()
            .ok_or_else(|| fail("registry index has no linux/amd64 candidate"))?;
        if platforms.next().is_some() {
            return Err(fail("registry index has multiple linux/amd64 manifests"));
        }
        let digest = entry["digest"]
            .as_str()
            .filter(|v| is_image_digest(v))
            .ok_or_else(|| fail("registry index member has an invalid digest"))?;
        (digest, child(digest)?)
    } else {
        (pushed, manifest.clone())
    };
    if resolved["schemaVersion"] != 2 || resolved["config"]["digest"] != image_id {
        return Err(fail(
            "published registry manifest does not reference the compared image configuration",
        ));
    }
    Ok(digest.into())
}

fn docker_log(label: &str, command: &mut Command, seconds: u64) -> Result<String> {
    let out = external::command_output(command, None, Duration::from_secs(seconds))?;
    let mut log = out.stdout;
    log.extend_from_slice(b"\n");
    log.extend_from_slice(&out.stderr);
    external::write_file(external::log_root()?.join(format!("{label}.log")), &log)?;
    if !out.status.success() {
        return Err(fail(format!(
            "{label} returned {} (see {label}.log)",
            out.status
        )));
    }
    Ok(String::from_utf8_lossy(&log).into_owned())
}

pub fn deploy() -> Result<()> {
    require_promotion()?;
    let expected_id = env::var("EXPECTED_IMAGE_ID")?;
    let capture_sha = env::var("CAPTURE_SHA256")?;
    let report = external::read_json("compared-candidate/promotion-v1.json")?;
    approve_report(&report, &expected_id, &capture_sha)?;
    if report["workflow"] != promotion_identity()? {
        return Err(fail(
            "promotion report belongs to a different workflow run, revision, or capture run",
        ));
    }
    let repo = env::var("GITHUB_REPOSITORY")?.to_ascii_lowercase();
    let mut parts = repo.split('/');
    let valid_part = |s: &str| {
        !s.is_empty()
            && s != "."
            && s != ".."
            && s.bytes().all(|c| {
                c.is_ascii_lowercase() || c.is_ascii_digit() || matches!(c, b'-' | b'_' | b'.')
            })
    };
    if !parts.next().is_some_and(valid_part)
        || !parts.next().is_some_and(valid_part)
        || parts.next().is_some()
    {
        return Err(fail("invalid GitHub repository identifier"));
    }
    let revision = env::var("GITHUB_SHA")?;
    if revision.len() != 40
        || !revision
            .bytes()
            .all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b))
    {
        return Err(fail("invalid GitHub commit identity"));
    }
    let kube = env::var("CANARY_KUBECONFIG")?;
    let token = env::var("REGISTRY_TOKEN")?;
    let actor = env::var("GITHUB_ACTOR")?;
    if kube.is_empty() || token.is_empty() || actor.is_empty() {
        return Err(fail("canary deployment credentials are incomplete"));
    }
    let folder = external::private_tempdir("destiny-canary")?;
    let kubeconfig = folder.path().join("kubeconfig");
    let cfg = kubeconfig
        .to_str()
        .ok_or_else(|| fail("non-UTF8 kubeconfig path"))?;
    let mut config_file = File::options()
        .write(true)
        .create_new(true)
        .mode(0o600)
        .open(&kubeconfig)?;
    std::io::Write::write_all(&mut config_file, kube.as_bytes())?;
    drop(config_file);
    let load_log = docker_log(
        "canary-image-load",
        Command::new("docker").args(["load", "--input", "compared-candidate/candidate.tar.gz"]),
        600,
    )?;
    if !load_log
        .lines()
        .any(|l| l.trim() == "Loaded image: destiny-services:ci")
        || external::docker_id("destiny-services:ci")? != expected_id
    {
        return Err(fail(
            "canary artifact did not load the compared candidate image",
        ));
    }
    let repository = format!("ghcr.io/{repo}/destiny-services");
    let tag = format!("{repository}:{revision}");
    let docker_config = folder.path().join("docker");
    fs::create_dir(&docker_config)?;
    let docker = || {
        let mut command = Command::new("docker");
        command.arg("--config").arg(&docker_config);
        command
    };
    let login = external::command_output(
        docker().args(["login", "ghcr.io", "-u", &actor, "--password-stdin"]),
        Some(token.as_bytes()),
        Duration::from_secs(60),
    )?;
    if !login.status.success() {
        return Err(fail(format!("registry login returned {}", login.status)));
    }
    external::run("canary-tag", "docker", &["tag", &expected_id, &tag])?;
    let push_log = docker_log("canary-push", docker().args(["push", &tag]), 600)?;
    let digest = pushed_digest(&push_log, &revision)?;
    let read_manifest = |digest: &str| -> Result<Value> {
        let reference = format!("{repository}@{digest}");
        let data = external::command_output(
            docker().args(["manifest", "inspect", &reference]),
            None,
            Duration::from_secs(60),
        )?;
        if !data.status.success() {
            return Err(fail(format!(
                "registry manifest {digest} unavailable: {}",
                data.status
            )));
        }
        let manifest = serde_json::from_slice(&data.stdout)?;
        external::write_file(
            external::log_root()?.join(format!("canary-manifest-{}.log", &digest[7..])),
            data.stdout,
        )?;
        Ok(manifest)
    };
    let platform = verified_platform_digest(
        &read_manifest(&digest)?,
        &digest,
        &expected_id,
        read_manifest,
    )?;
    let published = format!("{repository}@{platform}");
    github::output("image", &published)?;
    let namespace = "destiny-canary";
    external::run(
        "canary-secret",
        "kubectl",
        &[
            "--kubeconfig",
            cfg,
            "-n",
            namespace,
            "get",
            "secret",
            "destiny-secrets",
        ],
    )?;
    let manifest = folder.path().join("manifest.yaml");
    let overlay = external::output(
        "kubectl",
        &["--kubeconfig", cfg, "kustomize", "deploy/overlays/canary"],
    )?;
    external::write_file(&manifest, overlay)?;
    let target = manifest.to_str().ok_or_else(|| fail("non-UTF8 manifest"))?;
    external::run(
        "canary-pin",
        "python",
        &["shadow/pin_image.py", target, &published],
    )?;
    external::run(
        "canary-dryrun",
        "kubectl",
        &[
            "--kubeconfig",
            cfg,
            "apply",
            "--server-side",
            "--dry-run=server",
            "-f",
            target,
        ],
    )?;
    external::run(
        "canary-apply",
        "kubectl",
        &["--kubeconfig", cfg, "apply", "--server-side", "-f", target],
    )?;
    for (name, resource) in [
        ("canary-postgres", "statefulset/destiny-postgres"),
        ("canary-matchmaker", "deployment/destiny-matchmaker"),
        ("canary-replication", "deployment/destiny-replication"),
    ] {
        external::run(
            name,
            "kubectl",
            &[
                "--kubeconfig",
                cfg,
                "-n",
                namespace,
                "rollout",
                "status",
                resource,
                "--timeout=300s",
            ],
        )?;
    }
    let deadline = Instant::now() + Duration::from_secs(300);
    loop {
        let list = external::output(
            "kubectl",
            &[
                "--kubeconfig",
                cfg,
                "-n",
                namespace,
                "get",
                "gameservers.agones.dev",
                "-l",
                "agones.dev/fleet=destiny-simulation",
                "-o",
                "json",
            ],
        )?;
        let response: Value = serde_json::from_str(&list)?;
        let ready = response["items"].as_array().is_some_and(|items| {
            items.iter().any(|gs| {
                gs["status"]["state"] == "Ready"
                    && gs["spec"]["template"]["spec"]["containers"]
                        .as_array()
                        .is_some_and(|images| {
                            images
                                .iter()
                                .any(|v| v["name"] == "simulation" && v["image"] == published)
                        })
            })
        });
        if ready {
            break;
        }
        if Instant::now() >= deadline {
            return Err(fail(
                "canary fleet did not report a Ready GameServer running the approved image",
            ));
        }
        thread::sleep(Duration::from_secs(5));
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    fn digest(c: char) -> String {
        format!("sha256:{}", c.to_string().repeat(64))
    }

    #[test]
    fn compressed_image_bytes_publish_only_when_both_processes_succeed() {
        let dir = tempfile::tempdir().unwrap();
        let data = b"sample OCI archive data\0\x01".repeat(8192);
        let source = dir.path().join("source");
        fs::write(&source, &data).unwrap();
        let cat = || {
            let mut p = Command::new("cat");
            p.arg(&source);
            p
        };
        let gzip = || {
            let mut p = Command::new("gzip");
            p.args(["-1", "-n"]);
            p
        };
        let complete = dir.path().join("complete.gz");
        archive_pipeline(cat(), gzip(), &complete, Duration::from_secs(3)).unwrap();
        let read = Command::new("gzip")
            .args(["-d", "-c"])
            .arg(&complete)
            .output()
            .unwrap();
        assert!(read.status.success());
        assert_eq!(read.stdout, data);
        let failed = dir.path().join("failed.gz");
        for (writer, reader) in [
            (Command::new("false"), gzip()),
            (cat(), Command::new("false")),
        ] {
            assert!(archive_pipeline(writer, reader, &failed, Duration::from_secs(3)).is_err());
            assert!(!failed.exists());
        }
    }

    #[test]
    fn only_a_complete_live_report_for_the_actual_image_and_capture_is_approved() {
        let id = digest('b');
        let capture = "c".repeat(64);
        let report = json!({"version":1,"result":"pass","runs":3,"capture":{"source":"live"},
                            "candidate_identity":id,"capture_sha256":capture});
        assert!(approve_report(&report, &id, &capture).is_ok());
        for (field, value) in [
            ("result", json!("fail")),
            ("version", json!(0)),
            ("runs", json!(2)),
            ("runs", json!("3")),
            ("capture", json!({"source":"fixture"})),
            ("candidate_identity", json!(digest('d'))),
            ("capture_sha256", json!("d".repeat(64))),
        ] {
            let mut changed = report.clone();
            changed[field] = value;
            assert!(approve_report(&changed, &id, &capture).is_err(), "{field}");
        }
        assert!(approve_report(&report, "bad", &capture).is_err());
    }

    #[test]
    fn push_must_report_the_current_tags_unambiguous_lowercase_manifest_digest() {
        let tag = "d".repeat(40);
        let expected = digest('c');
        let good = format!("{tag}: digest: {expected} size: 491\n");
        assert_eq!(pushed_digest(&good, &tag).unwrap(), expected);
        for bad in [
            format!("an-old-tag: digest: {expected} size: 1"),
            format!("{tag}: digest: {expected} size: 0"),
            format!("{tag}: digest: sha256:INVALID size: 99"),
            format!("{good}{tag}: digest: {} size: 382", digest('1')),
            format!("{good}{tag}: digest: incomplete"),
        ] {
            assert!(pushed_digest(&bad, &tag).is_err(), "{bad}");
        }
    }

    #[test]
    fn an_index_pins_the_verified_platform_manifest_and_rejects_substituted_config() {
        let (pushed, platform, id) = (digest('a'), digest('b'), digest('c'));
        let manifest = json!({"schemaVersion":2,"config":{"digest":id}});
        assert_eq!(
            verified_platform_digest(&manifest, &pushed, &id, |_| panic!()).unwrap(),
            pushed
        );
        let target = json!({"platform":{"os":"linux","architecture":"amd64"},"digest":platform});
        let mut index = json!({"schemaVersion":2,"manifests":[target,{"platform":{"os":"unknown","architecture":"unknown"}}]});
        assert_eq!(
            verified_platform_digest(&index, &pushed, &id, |digest| {
                assert_eq!(digest, platform);
                Ok(manifest.clone())
            })
            .unwrap(),
            platform
        );
        assert!(
            verified_platform_digest(&index, &pushed, &id, |_| Ok(json!({"schemaVersion":2,
                  "config":{"digest":digest('1')}})))
            .is_err()
        );
        index["manifests"].as_array_mut().unwrap().push(target);
        assert!(verified_platform_digest(&index, &pushed, &id, |_| panic!()).is_err());
    }
}
