//! Private adapter to the Carbon engine. Its only I/O is a local child process.
use crate::{
    error::{Code, Error, Result},
    pb::{ApplyCommandRequest, BallRecord, BallRef},
};
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::{path::Path, process::Stdio, time::Duration};
use tokio::{
    io::{AsyncBufReadExt, AsyncReadExt, AsyncWriteExt, BufReader},
    process::{Child, ChildStdin, ChildStdout, Command},
};

#[derive(Clone, Debug, Serialize, Deserialize, PartialEq)]
#[serde(untagged, deny_unknown_fields)]
pub enum Outcome {
    Applied { ball: BallRef },
    Rejected(Error),
}

#[derive(Clone, Debug, Serialize, Deserialize, PartialEq)]
pub struct Frame {
    #[serde(with = "decimal")]
    pub tick: u64,
    pub outcomes: Vec<Outcome>,
    pub records: Vec<BallRecord>,
    pub live_ball_count: u64,
}

pub mod decimal {
    use serde::{Deserialize, Deserializer, Serializer};
    pub fn serialize<S: Serializer>(value: &u64, s: S) -> Result<S::Ok, S::Error> {
        s.serialize_str(&value.to_string())
    }
    pub fn deserialize<'de, D: Deserializer<'de>>(d: D) -> Result<u64, D::Error> {
        String::deserialize(d)?
            .parse()
            .map_err(serde::de::Error::custom)
    }
}

pub struct Native {
    _child: Child, // kill_on_drop also discards uncommitted in-memory effects
    input: ChildStdin,
    output: BufReader<ChildStdout>,
    pub tick: u64,
}

fn unavailable(e: impl std::fmt::Display) -> Error {
    tracing::error!(error = %e, "native simulation unavailable");
    Error::new(Code::Unavailable, "native simulation unavailable")
}

impl Native {
    pub async fn start(path: &Path, system: i64, interval: u32) -> Result<(Self, Frame)> {
        let mut child = Command::new(path)
            .kill_on_drop(true)
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::inherit())
            .spawn()
            .map_err(unavailable)?;
        let input = child.stdin.take().expect("piped stdin");
        let output = BufReader::new(child.stdout.take().expect("piped stdout"));
        let mut native = Self {
            _child: child,
            input,
            output,
            tick: 0,
        };
        let frame = native.exchange(json!({"op":"reset","solar_system_id":system.to_string(),"tick_interval_ms":interval})).await?;
        if frame.tick != 0
            || !frame.outcomes.is_empty()
            || frame.live_ball_count != 0
            || !frame.records.is_empty()
        {
            return Err(unavailable("invalid initial native state"));
        }
        Ok((native, frame))
    }

    pub async fn advance(&mut self, commands: &[ApplyCommandRequest]) -> Result<Frame> {
        let frame = self
            .exchange(json!({"op":"tick","commands":commands}))
            .await?;
        if self.tick.checked_add(1) != Some(frame.tick)
            || frame.outcomes.len() != commands.len()
            || frame.live_ball_count < frame.records.len() as u64
        {
            return Err(unavailable(
                "native tick, command count or live count mismatch",
            ));
        }
        self.tick = frame.tick;
        Ok(frame)
    }

    async fn exchange(&mut self, request: Value) -> Result<Frame> {
        let mut encoded = serde_json::to_vec(&request).map_err(unavailable)?;
        encoded.push(b'\n');
        let response = tokio::time::timeout(Duration::from_secs(30), async {
            self.input.write_all(&encoded).await?;
            self.input.flush().await?;
            let mut line = Vec::new();
            (&mut self.output)
                .take(128 * 1024 * 1024)
                .read_until(b'\n', &mut line)
                .await?;
            if !line.ends_with(b"\n") {
                return Err(std::io::Error::other(
                    "incomplete or oversized native frame",
                ));
            }
            Ok(line)
        })
        .await
        .map_err(unavailable)?
        .map_err(unavailable)?;
        serde_json::from_slice(&response).map_err(unavailable)
    }
}
