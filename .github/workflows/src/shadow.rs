//! Shadow/legacy acceptance, pinned reference replay, deliberate mutation rejection.
use crate::{Result, cluster, docs, external, fail, github, stage};
use serde_json::json;
use std::{
    collections::BTreeSet,
    env,
    fs::{self, File},
    path::{Path, PathBuf},
    process::{Command, Stdio},
    thread,
    time::{Duration, SystemTime, UNIX_EPOCH},
};

fn failures(results: impl IntoIterator<Item = Result<()>>) -> Result<()> {
    let errors: Vec<_> = results
        .into_iter()
        .filter_map(Result::err)
        .map(|e| e.to_string())
        .collect();
    if errors.is_empty() {
        Ok(())
    } else {
        Err(fail(errors.join("\n")))
    }
}

fn joined<T>(label: &str, result: thread::Result<Result<T>>) -> Result<T> {
    result.map_err(|_| fail(format!("{label} panicked")))?
}

fn category_names(category: &str) -> Result<BTreeSet<String>> {
    let catalog = fs::read_to_string(format!("roadmaps/test_suite/{category}.md"))?;
    let names: BTreeSet<_> = catalog
        .lines()
        .map(|line| {
            line.strip_prefix("- ")
                .map(str::to_string)
                .ok_or_else(|| fail("malformed acceptance catalog entry"))
        })
        .collect::<Result<_>>()?;
    if names.is_empty() || names.len() != catalog.lines().count() {
        return Err(fail(format!(
            "empty or duplicate acceptance selection in {category}"
        )));
    }
    Ok(names)
}

fn check_report(report: &serde_json::Value, expected: &BTreeSet<String>) -> Result<()> {
    let cases = report["results"]
        .as_object()
        .ok_or_else(|| fail("acceptance report has no cases"))?;
    if expected.is_empty()
        || report["version"] != 1
        || report["complete"] != true
        || report["selected"].as_u64() != Some(expected.len() as u64)
        || cases.len() != expected.len()
        || !expected
            .iter()
            .all(|name| cases.get(name).is_some_and(|row| row["status"] == "pass"))
    {
        return Err(fail(
            "acceptance report is incomplete, differs from the required selection, or contains a non-passing case",
        ));
    }
    Ok(())
}

fn roadmap(label: &str, args: &[&str], expected: &BTreeSet<String>, report: &str) -> Result<()> {
    let mut command = vec!["tests/e2e/run.py"];
    command.extend(args);
    command.extend(["--report", report]);
    let executed = external::run(label, "python", &command);
    let evidence =
        external::read_json(report).and_then(|document| check_report(&document, expected));
    failures([
        executed,
        evidence.map_err(|e| fail(format!("{label}: {report}: {e}"))),
    ])
}

pub fn contract() -> Result<()> {
    thread::scope(|s| {
        let audit =
            s.spawn(|| external::run("roadmap-audit", "python", &["tests/e2e/run.py", "--audit"]));
        let unit = s.spawn(|| {
            external::run(
                "roadmap-runner-unit",
                "python",
                &[
                    "-m",
                    "unittest",
                    "discover",
                    "-s",
                    "tests/e2e",
                    "-p",
                    "test_runner.py",
                    "-v",
                ],
            )
        });
        let compare = s.spawn(|| {
            let category = "shadow_gameplay_comparison";
            roadmap(
                "comparison-contract",
                &["--category", category],
                &category_names(category)?,
                "comparison.json",
            )
        });
        failures([
            joined("roadmap audit", audit.join()),
            joined("runner checks", unit.join()),
            joined("comparison contract", compare.join()),
        ])
    })
}

pub fn build_images() -> Result<String> {
    external::run(
        "native-image",
        "docker",
        &[
            "build",
            "--platform",
            "linux/amd64",
            "-t",
            "destiny-native:ci",
            "-f",
            "services/native/Dockerfile",
            ".",
        ],
    )?;
    external::run(
        "service-image",
        "docker",
        &[
            "build",
            "--platform",
            "linux/amd64",
            "--build-arg",
            "NATIVE_IMAGE=destiny-native:ci",
            "-t",
            "destiny-services:ci",
            "-f",
            "services/Dockerfile",
            ".",
        ],
    )?;
    let candidate_id = external::docker_id("destiny-services:ci")?;
    github::output("candidate_id", &candidate_id)?;
    Ok(candidate_id)
}

fn capture_native(reference_image: &str) -> Result<()> {
    let root = external::root()?;
    let evidence = root.join("build/shadow");
    fs::create_dir_all(&evidence)?;
    external::run(
        "native-capture",
        "docker",
        &[
            "run",
            "--rm",
            "--network=none",
            "--user",
            &format!("{}:{}", user_id()?, group_id()?),
            "--volume",
            &format!("{}:/observer/shadow:ro", root.join("shadow").display()),
            "--volume",
            &format!("{}:/evidence", evidence.display()),
            "-e",
            "DESTINY_SHADOW_TEST_CAPTURE=/evidence/ticker-integration-v1.ndjson",
            reference_image,
            "--python",
            "/observer/shadow/tests/live_native.py",
        ],
    )
}
fn user_id() -> Result<String> {
    external::output("id", &["-u"])
}
fn group_id() -> Result<String> {
    external::output("id", &["-g"])
}

struct DockerGuard {
    network: String,
    label: String,
    cleanup_finished: bool,
}

impl DockerGuard {
    fn new() -> Result<Self> {
        let stamp = SystemTime::now().duration_since(UNIX_EPOCH)?.as_nanos();
        let name = format!("destiny-shadow-{}-{stamp}", std::process::id());
        Ok(Self {
            label: format!("destiny.ci.shadow={name}"),
            network: name,
            cleanup_finished: false,
        })
    }

    fn database(&self) -> Result<()> {
        external::run(
            "shadow-network",
            "docker",
            &["network", "create", "--label", &self.label, &self.network],
        )?;
        let name = format!("{}-db", self.network);
        external::run(
            "shadow-db",
            "docker",
            &[
                "run",
                "-d",
                "--name",
                &name,
                "--label",
                &self.label,
                "--network",
                &self.network,
                "--network-alias",
                "shadow-db",
                "--tmpfs",
                "/var/lib/postgresql/data",
                "-e",
                "POSTGRES_DB=shadow",
                "-e",
                "POSTGRES_USER=shadow",
                "-e",
                "POSTGRES_PASSWORD=shadow",
                "postgres:17-bookworm",
            ],
        )?;
        external::retry_until("PostgreSQL readiness", Duration::from_secs(60), || {
            Ok(external::command_status(
                Command::new("docker")
                    .args([
                        "exec",
                        &name,
                        "pg_isready",
                        "-q",
                        "-h",
                        "127.0.0.1",
                        "-U",
                        "shadow",
                        "-d",
                        "shadow",
                    ])
                    .stdout(Stdio::null())
                    .stderr(Stdio::null()),
                Duration::from_secs(3),
            )?
            .success())
        })
    }

    fn candidate(&self, image: &str, faulty: bool) -> Result<String> {
        let role = if faulty { "faulty" } else { "candidate" };
        let name = format!("{}-{role}", self.network);
        let mut args = vec![
            "run",
            "-d",
            "--name",
            &name,
            "--label",
            &self.label,
            "-p",
            "127.0.0.1::8080",
            "--network",
            &self.network,
            "-e",
            "DATABASE_URL=postgres://shadow:shadow@shadow-db:5432/shadow",
            "-e",
            "DESTINY_ROLE=shadow",
            "-e",
            "DESTINY_BIND=0.0.0.0",
            "-e",
            "DESTINY_HTTP_PORT=8080",
        ];
        let mount;
        if faulty {
            mount = format!(
                "{}:/observer:ro",
                external::root()?.join("shadow/tests").display()
            );
            args.extend([
                "--volume",
                &mount,
                "-e",
                "DESTINY_NATIVE_BIN=/observer/fault-native",
            ]);
        }
        args.push(image);
        external::run(&format!("shadow-{role}-start"), "docker", &args)?;
        let origin = external::docker_origin(&name)?;
        external::ready_http(&name, &origin)?;
        Ok(format!("{origin}/shadow/v1/step"))
    }

    fn cleanup(&self) -> Result<()> {
        let filter = format!("label={}", self.label);
        let mut results = Vec::new();
        match external::output("docker", &["ps", "-aq", "--filter", &filter]) {
            Ok(ids) => {
                for id in ids.lines().filter(|s| !s.is_empty()) {
                    if !id.bytes().all(|b| b.is_ascii_hexdigit()) {
                        results.push(Err(fail("Docker returned an invalid owned container ID")));
                        continue;
                    }
                    results.push(external::run_timeout(
                        &format!("shadow-container-{id}"),
                        "docker",
                        &["logs", id],
                        Duration::from_secs(30),
                    ));
                    results.push(external::run_timeout(
                        &format!("shadow-remove-{id}"),
                        "docker",
                        &["rm", "--force", id],
                        Duration::from_secs(30),
                    ));
                }
            }
            Err(e) => results.push(Err(e)),
        }
        match external::output("docker", &["network", "ls", "-q", "--filter", &filter]) {
            Ok(ids) => {
                for id in ids.lines().filter(|s| !s.is_empty()) {
                    results.push(external::run_timeout(
                        "shadow-network-remove",
                        "docker",
                        &["network", "rm", id],
                        Duration::from_secs(30),
                    ));
                }
            }
            Err(e) => results.push(Err(e)),
        }
        failures(results)
    }
}

impl Drop for DockerGuard {
    fn drop(&mut self) {
        if !self.cleanup_finished
            && let Err(e) = self.cleanup()
        {
            eprintln!("shadow resource cleanup failed: {e}");
        }
    }
}

fn reference_argv(reference_image: &str) -> Result<String> {
    let root = external::root()?;
    Ok(serde_json::to_string(&vec![
        "docker",
        "run",
        "--rm",
        "-i",
        "--network=none",
        "-v",
        &format!("{}:/observer/shadow:ro", root.join("shadow").display()),
        reference_image,
        "--python",
        "/observer/shadow/reference.py",
    ])?)
}

fn scenarios(folder: &str) -> Result<Vec<PathBuf>> {
    let mut list = Vec::new();
    for item in fs::read_dir(folder)? {
        let path = item?.path();
        if path.extension().is_some_and(|ext| ext == "ndjson") {
            list.push(path);
        }
    }
    list.sort();
    if list.is_empty() {
        return Err(fail(format!("no reference scenarios in {folder}")));
    }
    Ok(list)
}

fn mirror_and_replay(
    endpoint: &str,
    image_id: &str,
    reference_image: &str,
    live_capture: bool,
) -> Result<()> {
    let reference = reference_argv(reference_image)?;
    let mut results = Vec::new();
    github::env_export("DESTINY_REFERENCE_ARGV", &reference)?;
    let revision =
        env::var("GITHUB_SHA").or_else(|_| external::output("git", &["rev-parse", "HEAD"]))?;
    for (index, fixture) in scenarios("shadow/scenarios")?.iter().enumerate() {
        let name = fixture.file_name().unwrap().to_string_lossy();
        if !Path::new("shadow/oracle/v1").join(name.as_ref()).is_file() {
            results.push(Err(fail(format!("missing pinned oracle for {name}"))));
            continue;
        }
        let stem = name.trim_end_matches(".ndjson");
        let result_path = format!("build/shadow/{stem}-reference-v1.ndjson");
        results.push(external::run(
            &format!("shadow-mirror-{index}"),
            "python",
            &[
                "-m",
                "shadow",
                "mirror",
                &fixture.to_string_lossy(),
                &result_path,
                "--reference-command",
                &reference,
                "--reference-revision",
                &revision,
                "--candidate-http",
                endpoint,
                "--timeout",
                "20",
            ],
        ));
    }
    for (index, capture) in scenarios("shadow/oracle/v1")?.iter().enumerate() {
        let name = capture.file_name().unwrap().to_string_lossy();
        let stem = name.trim_end_matches(".ndjson");
        results.push(external::run(
            &format!("shadow-replay-{index}"),
            "python",
            &[
                "-m",
                "shadow",
                "replay",
                &capture.to_string_lossy(),
                "--require-source",
                "fixture",
                "--scenario",
                &format!("shadow/scenarios/{name}"),
                "--reference-command",
                &reference,
                "--candidate-http",
                endpoint,
                "--candidate-identity",
                image_id,
                "--repeat",
                "3",
                "--timeout",
                "20",
                "--report",
                &format!("build/shadow/{stem}-differential-v1.json"),
            ],
        ));
    }
    if live_capture {
        results.push(external::run(
            "shadow-live-replay",
            "python",
            &[
                "-m",
                "shadow",
                "replay",
                "build/shadow/ticker-integration-v1.ndjson",
                "--require-source",
                "live",
                "--candidate-http",
                endpoint,
                "--candidate-identity",
                image_id,
                "--repeat",
                "3",
                "--timeout",
                "20",
                "--report",
                "build/shadow/ticker-integration-differential-v1.json",
            ],
        ));
    }
    failures(results)
}

fn negative_control(guard: &DockerGuard, image: &str) -> Result<()> {
    let endpoint = guard.candidate(image, true)?;
    let unexpected = Path::new("build/shadow/unexpected-pass.json");
    if unexpected.exists() {
        fs::remove_file(unexpected)?;
    }
    let stderr_path = Path::new("build/shadow/expected-divergence.txt");
    let code = external::status_redirect_stderr(
        "python",
        &[
            "-m",
            "shadow",
            "replay",
            "shadow/oracle/v1/ordered.ndjson",
            "--require-source",
            "fixture",
            "--scenario",
            "shadow/scenarios/ordered.ndjson",
            "--candidate-http",
            &endpoint,
            "--repeat",
            "1",
            "--timeout",
            "20",
            "--report",
            "build/shadow/unexpected-pass.json",
        ],
        stderr_path,
        Duration::from_secs(60),
    )?;
    let diagnostic = fs::read_to_string(stderr_path)?;
    stage::expect_divergence(
        code,
        unexpected.exists(),
        diagnostic.contains("candidate tick 2.ball[9007199254740993:1].positionM.x"),
    )
}

const LEGACY_REPLAY: [&str; 4] = [
    "test_a_candidate_reader_loads_a_pinned_legacy_full_state_and_continues_the_reference_flight_for_subsequent_ticks",
    "test_translating_an_isolated_scene_and_all_command_destinations_by_the_same_exact_offset_translates_the_observed_path_without_changing_velocity",
    "test_simulating_two_noninteracting_groups_together_or_apart_produces_equivalent_motion_for_each_group",
    "test_replaying_a_session_with_all_ball_ids_consistently_renamed_preserves_observable_trajectories_and_visibility_for_a_nontied_scene",
];

fn e2e(endpoint: Option<&str>, reference_image: &str) -> Result<()> {
    let path = "build/shadow/endpoint.json";
    let mount = format!(
        "{}:/acceptance:ro",
        external::root()?.join("tests/e2e/legacy").display()
    );
    let profile = json!({
        "shadow_candidate_http": endpoint,
        "channels": { "legacy": { "argv": [
            "docker", "run", "--rm", "-i", "--network=none", "--volume", mount,
            reference_image, "--python", "/acceptance/carbon_adapter.py"
        ]}}
    });
    external::write_file(path, serde_json::to_vec(&profile)?)?;
    let mut results = Vec::new();
    for (label, category, report) in [
        (
            "shadow-interchange",
            "shadow_interchange_and_integrity",
            "build/shadow/e2e-interchange.json",
        ),
        (
            "legacy-delivery",
            "legacy_update_delivery",
            "build/shadow/e2e-delivery.json",
        ),
    ] {
        results.push(category_names(category).and_then(|expected| {
            roadmap(
                label,
                &["--profile", path, "--category", category],
                &expected,
                report,
            )
        }));
    }
    let mut args = vec!["--profile", path];
    for name in LEGACY_REPLAY {
        args.extend(["--name", name]);
    }
    results.push(roadmap(
        "legacy-replay",
        &args,
        &LEGACY_REPLAY.map(String::from).into_iter().collect(),
        "build/shadow/e2e-replay.json",
    ));
    failures(results)
}

// Keep prior local evidence separate. A failed stage cannot publish an old success report.
struct EvidenceGuard(File);

impl Drop for EvidenceGuard {
    fn drop(&mut self) {
        if let Err(error) = self.0.unlock() {
            eprintln!("shadow evidence lock release failed: {error}");
        }
    }
}

fn start_evidence(dir: &Path) -> Result<EvidenceGuard> {
    fs::create_dir_all(dir)?;
    let lock = File::options()
        .create(true)
        .truncate(false)
        .write(true)
        .open(dir.join(".workflow-lock"))?;
    lock.try_lock()
        .map_err(|e| fail(format!("cannot own this checkout's shadow evidence: {e}")))?;
    let evidence_guard = EvidenceGuard(lock);
    let stamp = SystemTime::now().duration_since(UNIX_EPOCH)?.as_nanos();
    let previous = dir.join("history").join(stamp.to_string());
    for entry in fs::read_dir(dir)? {
        let path = entry?.path();
        let name = path.file_name().and_then(|n| n.to_str()).unwrap_or("");
        if name.ends_with("-reference-v1.ndjson")
            || name.ends_with("-differential-v1.json")
            || matches!(
                name,
                "ticker-integration-v1.ndjson"
                    | "expected-divergence.txt"
                    | "unexpected-pass.json"
                    | "cluster-smoke.txt"
                    | "endpoint.json"
                    | "e2e-interchange.json"
                    | "e2e-delivery.json"
                    | "e2e-replay.json"
                    | "promotion-v1.json"
                    | "candidate.tar.gz"
            )
        {
            fs::create_dir_all(&previous)?;
            fs::rename(&path, previous.join(name))?;
        }
    }
    Ok(evidence_guard)
}

pub fn differential() -> Result<()> {
    github::validate_promotion()?;
    let _evidence = start_evidence(Path::new("build/shadow"))?;
    let (image, unit) = thread::scope(|s| {
        let unit = s.spawn(|| {
            external::run(
                "shadow-unit",
                "python",
                &["-m", "unittest", "discover", "-s", "shadow/tests", "-v"],
            )
        });
        (
            joined("candidate image build", s.spawn(build_images).join()),
            joined("shadow unit", unit.join()),
        )
    });
    let image = match image {
        Ok(id) => id,
        Err(e) => return failures([Err(e), unit]),
    };
    let reference = external::docker_id("destiny-native:ci")?;
    let mut guard = DockerGuard::new()?;
    let (capture, database) = thread::scope(|s| {
        let capture = s.spawn(|| capture_native(&reference));
        let database = guard.database();
        (joined("native ticker capture", capture.join()), database)
    });
    let live_capture = capture.is_ok();
    let database_ready = database.is_ok();
    let mut results = vec![unit, capture, database];
    let endpoint = if database_ready {
        match guard.candidate(&image, false) {
            Ok(endpoint) => Some(endpoint),
            Err(e) => {
                results.push(Err(e));
                None
            }
        }
    } else {
        None
    };
    if let Some(endpoint) = &endpoint {
        results.push(mirror_and_replay(
            endpoint,
            &image,
            &reference,
            live_capture,
        ));
    }
    let negative = || {
        if database_ready {
            negative_control(&guard, &image)
        } else {
            Err(fail(
                "negative replay could not start without its isolated PostgreSQL",
            ))
        }
    };
    let cluster = || cluster::smoke(&image, "build/shadow/cluster-smoke.txt");
    let runtime = || e2e(endpoint.as_deref(), &reference);
    if thread::available_parallelism().is_ok_and(|n| n.get() >= 4) {
        thread::scope(|s| {
            let negative = s.spawn(negative);
            let cluster = s.spawn(cluster);
            results.push(runtime());
            results.push(joined("faulty candidate", negative.join()));
            results.push(joined("Agones acceptance", cluster.join()));
        });
    } else {
        results.extend([negative(), cluster(), runtime()]);
    }
    if results.iter().all(Result::is_ok) && github::is_promotion() {
        results.push(crate::canary::prepare_approved_capture(
            endpoint
                .as_deref()
                .ok_or_else(|| fail("approved comparison requires a live candidate"))?,
            &image,
        ));
    }
    let cleaned = guard.cleanup();
    guard.cleanup_finished = cleaned.is_ok();
    results.push(cleaned);
    failures(results)
}

pub fn prepush() -> Result<()> {
    // Avoid validating a different uncommitted tree than GitHub will check out.
    let changed = external::output("git", &["status", "--porcelain", "--untracked-files=no"])?;
    if !changed.is_empty() {
        return Err(fail(
            "pre-push refused: commit or restore tracked working-tree changes first",
        ));
    }
    let threads = thread::available_parallelism()
        .map(|x| x.get())
        .unwrap_or(2);
    if threads >= 4 {
        let (docs, contract, differential) = thread::scope(|scope| {
            let a = scope.spawn(docs::full);
            let b = scope.spawn(self::contract);
            let c = scope.spawn(self::differential);
            (a.join(), b.join(), c.join())
        });
        failures([
            joined("docs", docs),
            joined("contract", contract),
            joined("differential", differential),
        ])
    } else {
        failures([contract(), docs::full(), differential()])
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn required_cases_cannot_be_substituted_omitted_or_declared_unavailable() {
        let expected = ["a", "b"].map(String::from).into_iter().collect();
        let report = json!({"version":1,"complete":true,"selected":2,
                            "results":{"a":{"status":"pass"},"b":{"status":"pass"}}});
        assert!(check_report(&report, &expected).is_ok());
        for results in [
            json!({"a":{"status":"pass"}}),
            json!({"a":{"status":"pass"},"c":{"status":"pass"}}),
            json!({"a":{"status":"pass"},"b":{"status":"unavailable"}}),
        ] {
            let mut changed = report.clone();
            changed["results"] = results;
            assert!(check_report(&changed, &expected).is_err());
        }
        let mut partial = report;
        partial["complete"] = json!(false);
        assert!(check_report(&partial, &expected).is_err());
    }

    #[test]
    fn retry_preserves_previous_reports_outside_the_current_artifact_selection() {
        let root = tempfile::tempdir().unwrap();
        let file = root.path().join("promotion-v1.json");
        fs::write(&file, b"earlier attempt").unwrap();
        let guard = start_evidence(root.path()).unwrap();
        assert!(!file.exists());
        assert!(start_evidence(root.path()).is_err());
        let old = fs::read_dir(root.path().join("history"))
            .unwrap()
            .next()
            .unwrap()
            .unwrap()
            .path();
        assert_eq!(
            fs::read(old.join("promotion-v1.json")).unwrap(),
            b"earlier attempt"
        );
        let _duplicate = guard.0.try_clone().unwrap();
        drop(guard);
        start_evidence(root.path())
            .expect("failed to reacquire evidence lock after dropping guard");
    }
}
