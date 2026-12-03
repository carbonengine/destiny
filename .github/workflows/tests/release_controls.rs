//! Exercise the real promotion entry points with local files and no registry or cluster.
use destiny_workflows::canary;
use serde_json::json;
use sha2::{Digest, Sha256};
use std::{
    env, fs,
    os::unix::fs::symlink,
    path::{Path, PathBuf},
    process::Command,
};

#[test]
fn promotion_entrypoint_probe() {
    let Ok(operation) = env::var("DESTINY_PROMOTION_TEST_OPERATION") else {
        return;
    };
    let result = if operation == "capture" {
        canary::prepare_approved_capture(
            "http://127.0.0.1:9/shadow/v1/step",
            &format!("sha256:{}", "a".repeat(64)),
        )
    } else {
        canary::deploy()
    };
    let reason = result
        .expect_err("an invalid promotion reached its external dependencies")
        .to_string();
    assert!(
        reason.contains(&env::var("DESTINY_PROMOTION_TEST_REJECTION").unwrap()),
        "{reason}"
    );
    println!("confirmed promotion rejection");
}

fn probe(root: &Path, operation: &str, expected: &str, overrides: &[(&str, &str)]) {
    let out = Command::new(env::current_exe().unwrap())
        .current_dir(root)
        .env_clear()
        .env("PATH", env::var_os("PATH").unwrap())
        .env("GITHUB_REF", "refs/heads/main")
        .env("DEFAULT_BRANCH", "main")
        .env("GITHUB_EVENT_NAME", "workflow_dispatch")
        .env("DESTINY_PROMOTE_CANARY", "true")
        .env("GITHUB_REPOSITORY", "owner/project")
        .env("GITHUB_SHA", "1".repeat(40))
        .env("GITHUB_RUN_ID", "123")
        .env("CAPTURE_RUN_ID", "42")
        .env("CAPTURE_SHA256", "c".repeat(64))
        .env("EXPECTED_IMAGE_ID", format!("sha256:{}", "a".repeat(64)))
        .env("DESTINY_PROMOTION_TEST_OPERATION", operation)
        .env("DESTINY_PROMOTION_TEST_REJECTION", expected)
        .envs(overrides.iter().copied())
        .args(["--exact", "promotion_entrypoint_probe", "--nocapture"])
        .output()
        .unwrap();
    assert!(
        out.status.success(),
        "{}{}",
        String::from_utf8_lossy(&out.stdout),
        String::from_utf8_lossy(&out.stderr)
    );
    assert!(String::from_utf8_lossy(&out.stdout).contains("confirmed promotion rejection"));
}

#[test]
fn explicit_default_branch_approval_and_same_run_evidence_precede_publication() {
    let temp = tempfile::tempdir().unwrap();
    let root = temp.path();
    for (field, value, reason) in [
        (
            "DESTINY_PROMOTE_CANARY",
            "false",
            "explicit promotion request",
        ),
        ("DESTINY_PROMOTE_CANARY", "", "explicit promotion request"),
        ("GITHUB_EVENT_NAME", "pull_request", "workflow_dispatch"),
        ("GITHUB_REF", "refs/heads/another", "default branch"),
        ("CAPTURE_RUN_ID", "abc", "capture run ID"),
        ("CAPTURE_SHA256", "bad", "SHA-256"),
    ] {
        probe(root, "deploy", reason, &[(field, value)]);
    }
    fs::create_dir(root.join("compared-candidate")).unwrap();
    let report = json!({
        "version":1,"result":"pass","runs":3,"capture":{"source":"live"},
        "candidate_identity":format!("sha256:{}","a".repeat(64)),"capture_sha256":"c".repeat(64),
        "workflow":{"repository":"owner/project","revision":"1".repeat(40),"workflow_run_id":"999","capture_run_id":"42"}
    });
    fs::write(
        root.join("compared-candidate/promotion-v1.json"),
        serde_json::to_vec(&report).unwrap(),
    )
    .unwrap();
    probe(root, "deploy", "different workflow run", &[]);
    let mut mismatch = report;
    mismatch["candidate_identity"] = json!(format!("sha256:{}", "d".repeat(64)));
    fs::write(
        root.join("compared-candidate/promotion-v1.json"),
        serde_json::to_vec(&mismatch).unwrap(),
    )
    .unwrap();
    probe(root, "deploy", "identity/capture/three-replay", &[]);
}

#[test]
fn genuine_sealed_fixture_and_changed_capture_bytes_are_rejected_before_archive() {
    let temp = tempfile::tempdir().unwrap();
    let root = temp.path();
    let repo = PathBuf::from(env!("CARGO_MANIFEST_DIR"))
        .ancestors()
        .nth(2)
        .unwrap()
        .to_path_buf();
    fs::create_dir_all(root.join(".github/workflows")).unwrap();
    fs::write(root.join(".github/workflows/Cargo.toml"), b"").unwrap();
    fs::create_dir_all(root.join("build/approved-capture")).unwrap();
    fs::create_dir(root.join("build/shadow")).unwrap();
    symlink(repo.join("shadow"), root.join("shadow")).unwrap();
    let bytes = fs::read(repo.join("shadow/oracle/v1/ordered.ndjson")).unwrap();
    let hash = format!("{:x}", Sha256::digest(&bytes));
    fs::write(root.join("build/approved-capture/live.ndjson"), bytes).unwrap();
    probe(root, "capture", "approved live capture digest differs", &[]);
    probe(
        root,
        "capture",
        "promotion-replay",
        &[("CAPTURE_SHA256", &hash)],
    );
    let log = fs::read_to_string(root.join("build/ci/logs/promotion-replay.log")).unwrap();
    assert!(log.contains("expected live, received fixture"), "{log}");
    assert!(!root.join("build/shadow/promotion-v1.json").exists());
    assert!(!root.join("build/shadow/candidate.tar.gz").exists());
}
