use crate::{Result, fail};
use std::{env, fs::OpenOptions, io::Write};

pub fn validate_output(key: &str, value: &str) -> Result<()> {
    if key.is_empty()
        || !key.bytes().all(|c| c.is_ascii_alphanumeric() || c == b'_')
        || value.chars().any(|c| matches!(c, '\n' | '\r' | '\0'))
    {
        return Err(fail(
            "GitHub step output must be a single line and use a simple key",
        ));
    }
    Ok(())
}

fn positive_id(text: &str, name: &str) -> Result<u64> {
    if !text.bytes().all(|c| c.is_ascii_digit()) {
        return Err(fail(format!("invalid {name}")));
    }
    text.parse()
        .ok()
        .filter(|n| *n > 0)
        .ok_or_else(|| fail(format!("invalid {name}")))
}

fn check_origin(
    run: &serde_json::Value,
    repository: &str,
    branch: &str,
    id: u64,
    producer: u64,
) -> Result<()> {
    let from_repo = |object: &str| {
        run[object]["full_name"]
            .as_str()
            .is_some_and(|s| s.eq_ignore_ascii_case(repository))
    };
    if run["id"].as_u64() != Some(id)
        || run["workflow_id"].as_u64() != Some(producer)
        || !from_repo("repository")
        || !from_repo("head_repository")
        || run["head_branch"] != branch
        || run["status"] != "completed"
        || run["conclusion"] != "success"
        || !matches!(
            run["event"].as_str(),
            Some("push" | "schedule" | "workflow_dispatch" | "repository_dispatch")
        )
    {
        return Err(fail(
            "capture must come from the approved producer's successful default-branch run",
        ));
    }
    Ok(())
}

pub fn verify_capture_origin() -> Result<()> {
    if !is_promotion() {
        return Err(fail("capture approval requires a promotion dispatch"));
    }
    validate_promotion()?;
    let id = positive_id(&env::var("CAPTURE_RUN_ID")?, "capture run id")?;
    let producer = positive_id(
        &env::var("DESTINY_CAPTURE_WORKFLOW_ID").unwrap_or_default(),
        "trusted producer (set the repository variable DESTINY_CAPTURE_WORKFLOW_ID)",
    )?;
    let repo = env::var("GITHUB_REPOSITORY")?;
    let pieces: Vec<_> = repo.split('/').collect();
    if pieces.len() != 2
        || pieces.iter().any(|s| {
            s.is_empty()
                || *s == "."
                || *s == ".."
                || !s
                    .bytes()
                    .all(|c| c.is_ascii_alphanumeric() || matches!(c, b'-' | b'_' | b'.'))
        })
    {
        return Err(fail("invalid repository identity"));
    }
    let raw = crate::external::output("gh", &["api", &format!("repos/{repo}/actions/runs/{id}")])?;
    check_origin(
        &serde_json::from_str(&raw)?,
        &repo,
        &env::var("DEFAULT_BRANCH")?,
        id,
        producer,
    )
}

pub fn output(key: &str, value: &str) -> Result<()> {
    validate_output(key, value)?;
    match env::var_os("GITHUB_OUTPUT") {
        Some(path) => {
            let mut file = OpenOptions::new().append(true).open(path)?;
            writeln!(file, "{key}={value}")?;
        }
        None => eprintln!("LOCAL OUTPUT {key}={value}"),
    }
    Ok(())
}

pub fn env_export(key: &str, value: &str) -> Result<()> {
    validate_output(key, value)?;
    match env::var_os("GITHUB_ENV") {
        Some(path) => {
            let mut file = OpenOptions::new().append(true).open(path)?;
            writeln!(file, "{key}={value}")?;
        }
        None => eprintln!("LOCAL ENV {key}={value}"),
    }
    Ok(())
}

pub fn is_promotion() -> bool {
    matches!(env::var("DESTINY_PROMOTE_CANARY"), Ok(v) if v == "true")
}

pub fn validate_promotion() -> Result<()> {
    if !is_promotion() {
        return Ok(());
    }
    if env::var("GITHUB_EVENT_NAME").as_deref() != Ok("workflow_dispatch") {
        return Err(fail("canary promotion requires workflow_dispatch"));
    }
    let default = env::var("DEFAULT_BRANCH")?;
    if env::var("GITHUB_REF")? != format!("refs/heads/{default}") {
        return Err(fail("canary promotion requires the default branch"));
    }
    let run = env::var("CAPTURE_RUN_ID")?;
    if run.is_empty() || !run.bytes().all(|b| b.is_ascii_digit()) {
        return Err(fail("invalid approved capture run ID"));
    }
    let hash = env::var("CAPTURE_SHA256")?;
    if hash.len() != 64
        || !hash
            .bytes()
            .all(|b| b.is_ascii_hexdigit() && !b.is_ascii_uppercase())
    {
        return Err(fail("invalid approved capture SHA-256"));
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    #[test]
    fn accepted_run_matches_the_independent_source_and_requested_identity() {
        let run = json!({"id":81,"workflow_id":27,"repository":{"full_name":"game/destiny"},
                       "head_repository":{"full_name":"game/destiny"},"head_branch":"main",
                       "status":"completed","conclusion":"success","event":"schedule"});
        assert!(check_origin(&run, "Game/Destiny", "main", 81, 27).is_ok());
        for (field, wrong) in [
            ("id", json!(80)),
            ("workflow_id", json!(26)),
            ("head_branch", json!("feature")),
            ("status", json!("in_progress")),
            ("event", json!("pull_request")),
            ("conclusion", json!("failure")),
            ("repository", json!({"full_name":"test/destiny"})),
            ("head_repository", json!({"full_name":"test/destiny"})),
        ] {
            let mut other = run.clone();
            other[field] = wrong;
            assert!(
                check_origin(&other, "game/destiny", "main", 81, 27).is_err(),
                "{field}"
            );
        }
    }
}
