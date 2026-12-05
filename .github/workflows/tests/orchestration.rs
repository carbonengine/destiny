use destiny_workflows::{external, github, stage};
use std::{
    process::Command,
    time::{Duration, Instant},
};

#[test]
fn rejects_unexpected_stage_and_direct_shell() {
    assert!(stage::parse("not-a-stage").is_err());
    assert!(external::validate_executable("bash").is_err());
    assert!(external::validate_executable("sh").is_err());
    assert!(external::validate_executable("pwsh").is_err());
    assert!(external::validate_executable("docker").is_ok());
}

#[test]
fn rejects_multiline_step_output() {
    assert!(github::validate_output("id", "a\nb").is_err());
    assert!(github::validate_output("bad=x", "hi").is_err());
    assert!(github::validate_output("id", "sha256:abc").is_ok());
}

#[test]
fn expected_divergence_does_not_count_success_as_a_pass() {
    assert!(stage::expect_divergence(0, true, true).is_err());
    assert!(stage::expect_divergence(1, false, true).is_ok());
    assert!(stage::expect_divergence(1, true, true).is_err());
    assert!(stage::expect_divergence(2, false, true).is_err());
    assert!(stage::expect_divergence(1, false, false).is_err());
}

#[test]
fn paths_must_not_escape_workspace() {
    assert!(external::validate_relative_path("build/shadow/test.json").is_ok());
    assert!(external::validate_relative_path("../outside").is_err());
    assert!(external::validate_relative_path("/outside").is_err());
}

#[test]
fn captured_child_drains_both_streams_while_consuming_standard_input() {
    let payload = vec![b'x'; 200_000];
    let mut child = Command::new("python3");
    child.args([
        "-c",
        "import sys; sys.stderr.write('y'*100000); data=sys.stdin.buffer.read(); print(len(data))",
    ]);
    let out = external::command_output(&mut child, Some(&payload), Duration::from_secs(5)).unwrap();
    assert!(out.status.success());
    assert_eq!(out.stdout, b"200000\n");
    assert_eq!(out.stderr.len(), 100_000);
}

#[test]
fn descendants_holding_the_output_pipe_cannot_outlive_the_deadline() {
    let mut child = Command::new("python3");
    child.args(["-c","import sys,subprocess; subprocess.Popen([sys.executable,'-c','import time; time.sleep(15)'])"]);
    let start = Instant::now();
    let err = external::command_output(&mut child, None, Duration::from_millis(250)).unwrap_err();
    assert!(err.to_string().contains("deadline"), "{err}");
    assert!(start.elapsed() < Duration::from_secs(5));
}
