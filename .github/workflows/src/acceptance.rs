//! Black-box acceptance probes executed inside the Agones test Pod.
use crate::{Result, external, fail};
use serde_json::{Map, Value, json};
use std::{
    collections::HashSet,
    env, fs,
    io::{ErrorKind, Write},
    path::Path,
    process::{Command, Stdio},
    thread,
    time::{Duration, Instant},
};

pub const DEFAULT_CASES: &[&str] = &[
    "test_a_command_id_one_byte_short_or_long_returns_invalid_argument_and_a_valid_16_byte_id_succeeds",
    "test_a_spawn_receipt_names_the_requested_command_the_actual_ball_lifetime_and_the_authority_that_committed_it",
    "test_repeating_a_committed_spawn_after_its_ball_was_removed_returns_the_original_receipt_without_respawning_it",
    "test_the_commit_tick_on_a_visible_ship_spawn_receipt_is_the_first_tick_that_contains_its_new_lifetime",
    "test_a_gameplay_caller_without_scheduler_permission_cannot_relocate_or_retire_an_empty_or_live_match",
    "test_a_resolve_only_caller_can_read_an_existing_route_but_cannot_create_bindings_or_submit_commands",
];
const CASE_TIMEOUT: Duration = Duration::from_secs(180);

struct DeletePod<'a> {
    namespace: &'a str,
    pod: String,
    kubeconfig: Option<&'a Path>,
    deleted: bool,
}
impl DeletePod<'_> {
    fn delete(&mut self) -> Result<()> {
        k_output(
            self.namespace,
            self.kubeconfig,
            &[
                "--request-timeout=10s",
                "delete",
                &self.pod,
                "--ignore-not-found",
                "--wait=false",
            ],
        )?;
        self.deleted = true;
        Ok(())
    }
}
impl Drop for DeletePod<'_> {
    fn drop(&mut self) {
        if !self.deleted
            && let Err(error) = self.delete()
        {
            eprintln!(
                "Could not clean up {} in {}: {error}",
                self.pod, self.namespace
            );
        }
    }
}

fn k_args(namespace: &str, kubeconfig: Option<&Path>, args: &[&str]) -> Vec<String> {
    let mut result = Vec::new();
    if let Some(path) = kubeconfig {
        result.extend([
            "--kubeconfig".to_owned(),
            path.to_string_lossy().into_owned(),
        ]);
    }
    result.extend(["-n".to_owned(), namespace.to_owned()]);
    result.extend(args.iter().map(|x| (*x).to_owned()));
    result
}
fn k_output(namespace: &str, kubeconfig: Option<&Path>, args: &[&str]) -> Result<String> {
    let values = k_args(namespace, kubeconfig, args);
    let refs: Vec<&str> = values.iter().map(String::as_str).collect();
    external::output("kubectl", &refs)
}
fn k_run(label: &str, namespace: &str, kubeconfig: Option<&Path>, args: &[&str]) -> Result<()> {
    let values = k_args(namespace, kubeconfig, args);
    external::run_owned(label, "kubectl", &values)
}
fn k_status(label: &str, namespace: &str, kubeconfig: Option<&Path>, args: &[&str]) -> Result<i32> {
    let values = k_args(namespace, kubeconfig, args);
    let output = external::command_output(
        Command::new("kubectl").args(values),
        None,
        CASE_TIMEOUT + Duration::from_secs(15),
    )?;
    std::io::stdout().write_all(&output.stdout)?;
    std::io::stderr().write_all(&output.stderr)?;
    let mut log = fs::File::create(external::log_root()?.join(format!("{label}.log")))?;
    log.write_all(&output.stdout)?;
    log.write_all(&output.stderr)?;
    writeln!(log, "kubectl exited with {}", output.status)?;
    Ok(output.status.code().unwrap_or(-1))
}

fn select(names: &[String]) -> Result<Vec<String>> {
    let chosen: Vec<String> = if names.is_empty() {
        DEFAULT_CASES.iter().map(|s| (*s).into()).collect()
    } else {
        names.to_vec()
    };
    let mut seen = HashSet::new();
    for name in &chosen {
        if !name.starts_with("test_")
            || name.len() == 5
            || !name
                .bytes()
                .all(|b| b.is_ascii_lowercase() || b.is_ascii_digit() || b == b'_')
            || !seen.insert(name)
        {
            return Err(fail(format!(
                "invalid or repeated acceptance test name {name:?}"
            )));
        }
    }
    Ok(chosen)
}

pub(crate) fn clear_report(path: &Path) -> Result<()> {
    match fs::remove_file(path) {
        Ok(()) => Ok(()),
        Err(e) if e.kind() == ErrorKind::NotFound => Ok(()),
        Err(e) => Err(e.into()),
    }
}

pub(crate) fn publish(path: &Path, bytes: &[u8]) -> Result<()> {
    let parent = path
        .parent()
        .filter(|p| !p.as_os_str().is_empty())
        .unwrap_or(Path::new("."));
    fs::create_dir_all(parent)?;
    let mut file = tempfile::NamedTempFile::new_in(parent)?;
    file.write_all(bytes)?;
    file.persist(path)?;
    Ok(())
}

fn case_result(name: &str, document: Value, code: i32) -> Result<Value> {
    let entries = document["results"]
        .as_object()
        .ok_or_else(|| fail("missing probe results"))?;
    if document["version"] != 1
        || document["complete"] == false
        || document.get("selected").is_some_and(|count| count != 1)
        || entries.len() != 1
        || !entries.contains_key(name)
    {
        return Err(fail(format!(
            "unexpected or incomplete probe report for {name}"
        )));
    }
    let result = &entries[name];
    let status = result["status"]
        .as_str()
        .ok_or_else(|| fail(format!("missing status for {name}")))?;
    if !matches!(status, "pass" | "fail" | "unavailable" | "missing")
        || (status == "pass") != (code == 0)
    {
        return Err(fail(format!(
            "inconsistent probe exit code {code} and status {status:?} for {name}"
        )));
    }
    Ok(result.clone())
}

fn checkpoint(path: &Path, results: &Map<String, Value>, selected: usize) -> Result<()> {
    publish(
        path,
        &serde_json::to_vec_pretty(&json!({
            "version":1, "selected":selected, "complete":results.len() == selected, "results":results
        }))?,
    )
}

pub fn run(
    namespace: &str,
    image: &str,
    report: &str,
    names: &[String],
    kubeconfig: Option<&Path>,
) -> Result<()> {
    if namespace.is_empty() || image.is_empty() || report.is_empty() {
        return Err(fail("acceptance arguments are required"));
    }
    clear_report(Path::new(report))?;
    let chosen = select(names)?;
    let mut results = Map::new();
    checkpoint(Path::new(report), &results, chosen.len())?;
    let executable = env::current_exe()?.with_file_name("ci-acceptance");
    if !executable.is_file() {
        return Err(fail(format!(
            "missing packaged acceptance executable {}",
            executable.display()
        )));
    }
    let scratch = external::private_tempdir("destiny-acceptance-")?;
    // Render the Pod even when the requested image matches the template.
    let image_patch = json!([
        {"op": "test", "path": "/spec/containers/0/name", "value": "probe"},
        {"op": "replace", "path": "/spec/containers/0/image", "value": image},
    ])
    .to_string();
    let pod = external::output(
        "kubectl",
        &[
            "patch",
            "--local",
            "--type=json",
            "-f",
            "shadow/ci/acceptance-pod.yaml",
            "--patch",
            &image_patch,
            "-o",
            "json",
        ],
    )?;
    let mut spec: Value = serde_json::from_str(&pod)?;
    let metadata = spec["metadata"]
        .as_object_mut()
        .ok_or_else(|| fail("acceptance Pod has no metadata"))?;
    metadata.remove("generateName");
    let name = format!("destiny-acceptance-{}", crate::cluster::uuid()?);
    metadata.insert("name".into(), json!(name));
    let pod_yaml_path = scratch.path().join("acceptance.json");
    fs::write(&pod_yaml_path, serde_json::to_vec(&spec)?)?;
    let mut guard = DeletePod {
        namespace,
        pod: format!("pod/{name}"),
        kubeconfig,
        deleted: false,
    };
    let created = k_output(
        namespace,
        kubeconfig,
        &[
            "create",
            "-f",
            &pod_yaml_path.to_string_lossy(),
            "-o",
            "name",
        ],
    )?;
    if created != guard.pod {
        return Err(fail(format!(
            "kubectl returned an unexpected Pod: {created}"
        )));
    }
    k_run(
        "acceptance-pod",
        namespace,
        kubeconfig,
        &["wait", "--for=condition=Ready", &created, "--timeout=90s"],
    )?;
    k_run(
        "acceptance-mkdir",
        namespace,
        kubeconfig,
        &["exec", &created, "--", "mkdir", "-p", "/tmp/suite"],
    )?;
    let archive_path = scratch.path().join("suite.tar.gz");
    external::run(
        "acceptance-tar",
        "tar",
        &[
            "--exclude=__pycache__",
            "-czf",
            &archive_path.to_string_lossy(),
            "tests/e2e",
            "roadmaps/test_suite",
            "proto",
            "-C",
            &executable
                .parent()
                .ok_or_else(|| fail("missing CI binary directory"))?
                .to_string_lossy(),
            "ci-acceptance",
        ],
    )?;
    let archive_file = fs::File::open(&archive_path)?;
    let status = external::command_status(
        Command::new("kubectl")
            .args(k_args(
                namespace,
                kubeconfig,
                &[
                    "exec",
                    "-i",
                    &created,
                    "--",
                    "tar",
                    "-xzf",
                    "-",
                    "-C",
                    "/tmp/suite",
                ],
            ))
            .stdin(Stdio::from(archive_file)),
        Duration::from_secs(90),
    )?;
    if !status.success() {
        return Err(fail(format!(
            "kubectl acceptance archive transfer: {status}"
        )));
    }

    let mut any_failure = false;
    for (index, name) in chosen.iter().enumerate() {
        let deadline = Instant::now() + Duration::from_secs(120);
        loop {
            let gs = k_output(
                namespace,
                kubeconfig,
                &[
                    "get",
                    "gameservers.agones.dev",
                    "-l",
                    "agones.dev/fleet=destiny-simulation",
                    "-o",
                    "json",
                ],
            )?;
            let ready = serde_json::from_str::<Value>(&gs)?["items"]
                .as_array()
                .is_some_and(|items| {
                    items.iter().any(|item| {
                        item["status"]["state"] == "Ready"
                            && item["metadata"]["deletionTimestamp"].is_null()
                            && item["metadata"]["labels"]["destiny.carbon/allocation-id"].is_null()
                    })
                });
            if ready {
                break;
            }
            if Instant::now() >= deadline {
                return Err(fail(format!("no Ready GameServer before {name}")));
            }
            thread::sleep(Duration::from_secs(2));
        }
        let remote_report = format!("/tmp/{name}.json");
        let code = k_status(
            &format!("acceptance-test-{index}"),
            namespace,
            kubeconfig,
            &[
                "exec",
                &created,
                "--",
                "/tmp/suite/ci-acceptance",
                "--in-pod",
                name,
                &remote_report,
            ],
        )?;
        let report_text = k_output(
            namespace,
            kubeconfig,
            &["exec", &created, "--", "cat", &remote_report],
        )?;
        let result = case_result(name, serde_json::from_str(&report_text)?, code)?;
        if result["status"] != "pass" {
            any_failure = true;
        }
        results.insert(name.clone(), result);
        checkpoint(Path::new(report), &results, chosen.len())?;
    }
    guard.delete()?;
    if any_failure {
        return Err(fail("at least one in-cluster acceptance test failed"));
    }
    Ok(())
}

fn client_profile(credentials: &Value) -> Result<Value> {
    let rows = credentials
        .as_array()
        .ok_or_else(|| fail("invalid client credential file"))?;
    let mut identities = Map::new();
    for row in rows {
        let principal = row["principal"]
            .as_str()
            .filter(|s| !s.is_empty())
            .ok_or_else(|| fail("missing credential principal"))?;
        let authorization = row["authorization"]
            .as_str()
            .filter(|s| !s.is_empty())
            .ok_or_else(|| fail("missing client authorization"))?;
        let mut identity = json!({"authorization": authorization});
        if let Some(instance) = row.get("application_instance_uuid") {
            if !instance.is_string() {
                return Err(fail("invalid application instance UUID"));
            }
            identity["application_instance_uuid"] = instance.clone();
        }
        if identities.insert(principal.to_owned(), identity).is_some() {
            return Err(fail("duplicate client credential principal"));
        }
    }
    if let Some(gameplay) = identities
        .get("gameplay")
        .filter(|row| row.get("application_instance_uuid").is_some())
        .cloned()
    {
        identities.entry("bound_gameplay").or_insert(gameplay);
    }
    Ok(json!({"serving": {
        "binding":"http-protojson",
        "matchmaker":{"http-protojson":"http://destiny-matchmaker:8080","grpc":"destiny-matchmaker:50051"},
        "identities":identities, "timeout_seconds":20
    }}))
}

/// Prepare the short-lived client identity inside the Pod that mounts its Secret.
pub fn in_pod(name: &str, report: &str) -> Result<()> {
    select(&[name.to_owned()])?;
    let contents = fs::read("/var/run/destiny-test/credentials.json")?;
    let profile = client_profile(&serde_json::from_slice(&contents)?)?;
    let scratch = external::private_tempdir("destiny-probe-")?;
    let path = scratch.path().join("profile.json");
    publish(&path, &serde_json::to_vec(&profile)?)?;
    let suite = Path::new("/tmp/suite/tests/e2e");
    let mut paths = vec![suite.to_path_buf()];
    if let Some(previous) = env::var_os("PYTHONPATH") {
        paths.extend(env::split_paths(&previous));
    }
    let status = external::command_status(
        Command::new("/opt/destiny-native/bin/destiny-native")
            .env("PYTHONPATH", env::join_paths(paths)?)
            .arg("--python")
            .arg(suite.join("run.py"))
            .arg("--profile")
            .arg(path)
            .args(["--name", name, "--report", report]),
        CASE_TIMEOUT,
    )?;
    if status.success() {
        Ok(())
    } else {
        Err(fail(format!("{name} exited with {status}")))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn case_selection_rejects_duplicates_and_globs_before_starting_a_pod() {
        assert_eq!(select(&[]).unwrap().len(), DEFAULT_CASES.len());
        assert!(select(&["test_a".into(), "test_a".into()]).is_err());
        assert!(select(&["test_a*".into()]).is_err());
        assert!(select(&["test_".into()]).is_err());
    }

    #[test]
    fn an_interrupted_or_inconsistent_case_cannot_publish_passing_evidence() {
        let mut result = json!({"version":1,"complete":true,"selected":1,"results":{"test_a":{"status":"pass"}}});
        assert!(case_result("test_a", result.clone(), 0).is_ok());
        assert!(case_result("test_a", result.clone(), 1).is_err());
        assert!(case_result("test_b", result.clone(), 0).is_err());
        result["complete"] = json!(false);
        assert!(case_result("test_a", result, 0).is_err());
    }

    #[test]
    fn pod_profile_preserves_explicit_bound_principals_and_omits_role_configuration() {
        let rows = json!([{"principal":"gameplay","authorization":"a","application_instance_uuid":"A","capabilities":["place"]},
                          {"principal":"bound_gameplay","authorization":"b","application_instance_uuid":"B"}]);
        let ids = &client_profile(&rows).unwrap()["serving"]["identities"];
        assert_eq!(
            ids["gameplay"],
            json!({"authorization":"a","application_instance_uuid":"A"})
        );
        assert_eq!(ids["bound_gameplay"]["authorization"], "b");
        assert!(client_profile(&json!([rows[0], rows[0]])).is_err());
        assert_eq!(
            client_profile(&json!([rows[0]])).unwrap()["serving"]["identities"]["bound_gameplay"],
            ids["gameplay"]
        );
    }
}
