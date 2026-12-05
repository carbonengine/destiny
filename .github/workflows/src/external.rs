//! Shell-free native subprocess execution, bounded duration and persisted diagnostics.
use crate::{Result, fail};
use std::{
    env,
    fs::{self, File, OpenOptions},
    io::{self, Read, Write},
    os::unix::process::CommandExt,
    path::{Component, Path, PathBuf},
    process::{Child, Command, ExitStatus, Output, Stdio},
    sync::{Arc, Mutex},
    thread,
    time::{Duration, Instant},
};

pub fn validate_executable(name: &str) -> Result<()> {
    let basename = Path::new(name)
        .file_name()
        .and_then(|n| n.to_str())
        .unwrap_or(name)
        .to_ascii_lowercase();
    if [
        "bash",
        "sh",
        "zsh",
        "fish",
        "pwsh",
        "powershell",
        "cmd.exe",
        "cmd",
    ]
    .contains(&basename.as_str())
    {
        return Err(fail("CI commands must not spawn a shell"));
    }
    if name.is_empty() {
        return Err(fail("executable is empty"));
    }
    Ok(())
}

pub fn validate_relative_path(path: &str) -> Result<()> {
    if path.is_empty()
        || Path::new(path)
            .components()
            .any(|c| !matches!(c, Component::Normal(_) | Component::CurDir))
    {
        return Err(fail(format!("unsafe repository-relative path: {path}")));
    }
    Ok(())
}

pub fn root() -> Result<PathBuf> {
    let path = env::current_dir()?;
    if !path.join(".github/workflows/Cargo.toml").is_file() {
        return Err(fail(format!(
            "run from the Destiny repository root: {}",
            path.display()
        )));
    }
    Ok(path)
}

pub fn ensure_dir(path: impl AsRef<Path>) -> Result<()> {
    fs::create_dir_all(path)?;
    Ok(())
}

pub fn log_root() -> Result<PathBuf> {
    let dir = root()?.join("build/ci/logs");
    ensure_dir(&dir)?;
    Ok(dir)
}

fn log_path(label: &str) -> Result<PathBuf> {
    if label.is_empty()
        || !label
            .chars()
            .all(|c| c.is_ascii_alphanumeric() || matches!(c, '_' | '-'))
    {
        return Err(fail("invalid log label"));
    }
    Ok(log_root()?.join(format!("{label}.log")))
}

pub fn private_tempdir(prefix: &str) -> Result<tempfile::TempDir> {
    use std::os::unix::fs::PermissionsExt;
    Ok(tempfile::Builder::new()
        .prefix(prefix)
        .permissions(fs::Permissions::from_mode(0o700))
        .tempdir()?)
}

fn copy_stream<R: Read>(
    mut source: R,
    to_stderr: bool,
    logfile: Arc<Mutex<File>>,
) -> io::Result<()> {
    let mut buffer = [0u8; 8192];
    loop {
        let count = source.read(&mut buffer)?;
        if count == 0 {
            break;
        }
        {
            let mut out = logfile
                .lock()
                .map_err(|_| io::Error::other("log lock poisoned"))?;
            out.write_all(&buffer[..count])?;
        }
        if to_stderr {
            io::stderr().lock().write_all(&buffer[..count])?;
        } else {
            io::stdout().lock().write_all(&buffer[..count])?;
        }
    }
    Ok(())
}

fn spawn(command: &mut Command) -> Result<Child> {
    validate_executable(
        command
            .get_program()
            .to_str()
            .ok_or_else(|| fail("invalid executable name"))?,
    )?;
    Ok(command.process_group(0).spawn()?)
}

fn wait_with_deadline(
    child: &mut Child,
    deadline: Instant,
    streams_done: impl Fn() -> bool,
) -> Result<ExitStatus> {
    loop {
        // Keep the leader unreaped while a descendant holds a pipe. Its PID
        // then continues to identify this particular command's process group.
        if streams_done()
            && let Some(status) = child.try_wait()?
        {
            return Ok(status);
        }
        if Instant::now() >= deadline {
            // SAFETY: spawn created a process group with this live child's PID.
            unsafe {
                libc::kill(-(child.id() as i32), libc::SIGKILL);
            }
            let _ = child.kill();
            child.wait()?;
            return Err(fail("native command exceeded its deadline"));
        }
        thread::sleep(Duration::from_millis(15));
    }
}

pub fn command_status(command: &mut Command, timeout: Duration) -> Result<ExitStatus> {
    let mut child = spawn(command)?;
    wait_with_deadline(&mut child, Instant::now() + timeout, || true)
}

fn capture(mut pipe: impl Read) -> io::Result<Vec<u8>> {
    const LIMIT: u64 = 16 * 1024 * 1024;
    let mut bytes = Vec::new();
    pipe.by_ref().take(LIMIT + 1).read_to_end(&mut bytes)?;
    if bytes.len() as u64 > LIMIT {
        io::copy(&mut pipe, &mut io::sink())?;
        return Err(io::Error::other("command output exceeded 16 MiB"));
    }
    Ok(bytes)
}

/// Run a short command with bounded captured output and optional private stdin.
pub fn command_output(
    command: &mut Command,
    input: Option<&[u8]>,
    timeout: Duration,
) -> Result<Output> {
    use std::io::{Seek, SeekFrom};
    // A private unlinked file avoids blocking a writer on a peer that exits
    // early or stops reading, including during registry authentication.
    if let Some(bytes) = input {
        let mut file = tempfile::tempfile()?;
        file.write_all(bytes)?;
        file.seek(SeekFrom::Start(0))?;
        command.stdin(file);
    }
    let mut child = spawn(command.stdout(Stdio::piped()).stderr(Stdio::piped()))?;
    let stdout = child.stdout.take().ok_or_else(|| fail("missing stdout"))?;
    let stderr = child.stderr.take().ok_or_else(|| fail("missing stderr"))?;
    let out = thread::spawn(move || capture(stdout));
    let err = thread::spawn(move || capture(stderr));
    let status = wait_with_deadline(&mut child, Instant::now() + timeout, || {
        out.is_finished() && err.is_finished()
    })?;
    Ok(Output {
        status,
        stdout: out.join().map_err(|_| fail("stdout reader panicked"))??,
        stderr: err.join().map_err(|_| fail("stderr reader panicked"))??,
    })
}

/// Stream stdout/stderr to the GitHub log and save an artifact on disk.
/// Set `DESTINY_CI_COMMAND_TIMEOUT_SECONDS` to change the default 90-minute bound.
pub fn run(label: &str, program: &str, args: &[&str]) -> Result<()> {
    run_timeout(
        label,
        program,
        args,
        Duration::from_secs(
            env::var("DESTINY_CI_COMMAND_TIMEOUT_SECONDS")
                .ok()
                .and_then(|v| v.parse().ok())
                .unwrap_or(5_400),
        ),
    )
}

pub fn run_timeout(label: &str, program: &str, args: &[&str], timeout: Duration) -> Result<()> {
    validate_executable(program)?;
    let logfile = log_path(label)?;
    let file = OpenOptions::new()
        .create(true)
        .append(true)
        .open(&logfile)?;
    let file = Arc::new(Mutex::new(file));
    let command = format!("RUN {program} {args:?}\n");
    eprint!("{command}");
    file.lock()
        .map_err(|_| fail("log lock poisoned"))?
        .write_all(command.as_bytes())?;

    let mut child = spawn(
        Command::new(program)
            .args(args)
            .stdout(Stdio::piped())
            .stderr(Stdio::piped()),
    )?;
    let stdout = child
        .stdout
        .take()
        .ok_or_else(|| fail("missing child stdout"))?;
    let stderr = child
        .stderr
        .take()
        .ok_or_else(|| fail("missing child stderr"))?;
    let first = Arc::clone(&file);
    let second = Arc::clone(&file);
    let a = thread::spawn(move || copy_stream(stdout, false, first));
    let b = thread::spawn(move || copy_stream(stderr, true, second));
    let status = wait_with_deadline(&mut child, Instant::now() + timeout, || {
        a.is_finished() && b.is_finished()
    })?;
    let a_result = a.join().map_err(|_| fail("stdout forwarding panicked"))?;
    let b_result = b.join().map_err(|_| fail("stderr forwarding panicked"))?;
    a_result?;
    b_result?;
    let finish = format!("EXIT {status}\n");
    file.lock()
        .map_err(|_| fail("log lock poisoned"))?
        .write_all(finish.as_bytes())?;
    if !status.success() {
        return Err(fail(format!("{label}: {program} returned {status}")));
    }
    Ok(())
}

pub fn run_owned(label: &str, program: &str, args: &[String]) -> Result<()> {
    let args: Vec<&str> = args.iter().map(String::as_str).collect();
    run(label, program, &args)
}

/// Short output-oriented operations (e.g. Docker inspect, kubectl queries).
pub fn output(program: &str, args: &[&str]) -> Result<String> {
    let outcome = command_output(
        Command::new(program).args(args),
        None,
        Duration::from_secs(60),
    )?;
    if !outcome.status.success() {
        return Err(fail(format!(
            "{program} {args:?}: {}: {}",
            outcome.status,
            String::from_utf8_lossy(&outcome.stderr)
        )));
    }
    Ok(String::from_utf8(outcome.stdout)?.trim().to_owned())
}

/// Return the exit status rather than rejecting it; used exclusively for negative controls.
pub fn status(label: &str, program: &str, args: &[&str]) -> Result<i32> {
    let code = command_status(Command::new(program).args(args), Duration::from_secs(90))?
        .code()
        .unwrap_or(-1);
    let path = log_path(label)?;
    let mut file = OpenOptions::new().append(true).create(true).open(path)?;
    writeln!(file, "EXIT {program} {args:?}: {code}")?;
    Ok(code)
}

/// Expected-failure subprocess with a hard timeout and a captured stderr artifact.
pub fn status_redirect_stderr(
    program: &str,
    args: &[&str],
    stderr: &Path,
    timeout: Duration,
) -> Result<i32> {
    validate_executable(program)?;
    if let Some(parent) = stderr.parent() {
        fs::create_dir_all(parent)?;
    }
    let status = command_status(
        Command::new(program)
            .args(args)
            .stderr(Stdio::from(File::create(stderr)?)),
        timeout,
    )?;
    Ok(status.code().unwrap_or(-1))
}

pub fn write_file(path: impl AsRef<Path>, data: impl AsRef<[u8]>) -> Result<()> {
    let path = path.as_ref();
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent)?;
    }
    fs::write(path, data)?;
    Ok(())
}

pub fn read_json(path: impl AsRef<Path>) -> Result<serde_json::Value> {
    Ok(serde_json::from_slice(&fs::read(path)?)?)
}

pub fn docker_id(image: &str) -> Result<String> {
    output("docker", &["image", "inspect", "-f", "{{.Id}}", image])
}

pub fn docker_origin(container: &str) -> Result<String> {
    let port = output("docker", &["port", container, "8080/tcp"])?;
    // Docker may report 127.0.0.1:NNNN or [::]:NNNN; resolve the IPv4 host mapping.
    let address = port
        .lines()
        .find(|line| line.starts_with("127.0.0.1:"))
        .or_else(|| port.lines().next())
        .ok_or_else(|| fail("docker did not publish an HTTP port"))?;
    if !address.starts_with("127.0.0.1:") {
        return Err(fail(format!("unexpected Docker host binding: {address}")));
    }
    Ok(format!("http://{address}"))
}

pub fn retry_until(
    label: &str,
    timeout: Duration,
    mut check: impl FnMut() -> Result<bool>,
) -> Result<()> {
    let deadline = Instant::now() + timeout;
    loop {
        match check() {
            Ok(true) => return Ok(()),
            Ok(false) => {}
            Err(e) => eprintln!("{label}: waiting: {e}"),
        }
        if Instant::now() >= deadline {
            return Err(fail(format!("{label} timed out")));
        }
        thread::sleep(Duration::from_secs(1));
    }
}

pub fn ready_http(container: &str, origin: &str) -> Result<()> {
    retry_until("candidate readiness", Duration::from_secs(90), || {
        let is_running = output(
            "docker",
            &["inspect", "-f", "{{.State.Running}}", container],
        )?;
        if is_running != "true" {
            return Err(fail(format!("container {container} exited")));
        }
        Ok(Command::new("curl")
            .args(["-fsS", "--max-time", "2", &format!("{origin}/readyz")])
            .stdout(Stdio::null())
            .stderr(Stdio::null())
            .status()?
            .success())
    })
}

pub fn recursive_files(path: impl AsRef<Path>) -> Result<Vec<PathBuf>> {
    let mut queue = vec![path.as_ref().to_path_buf()];
    let mut files = Vec::new();
    while let Some(p) = queue.pop() {
        if !p.exists() {
            continue;
        }
        if p.is_file() {
            files.push(p);
        } else if p.is_dir() {
            for item in fs::read_dir(p)? {
                queue.push(item?.path());
            }
        }
    }
    files.sort();
    Ok(files)
}
