use crate::{
    engine::{Frame, Native, Outcome},
    error::{Code, Error, Result},
    pb::{
        apply_command_request::Command, ApplyCommandRequest, ApplyCommandResponse, MatchAuthority,
    },
};
use prost::Message;
use sqlx::{types::Json, PgPool, Postgres, Row, Transaction};
use std::{
    path::{Path, PathBuf},
    time::Duration,
};

pub async fn migrate(pool: &PgPool) -> Result<()> {
    let mut tx = pool.begin().await?;
    sqlx::query("SELECT pg_advisory_xact_lock(-104192577)")
        .execute(&mut *tx)
        .await?;
    sqlx::raw_sql(include_str!("../sql/placement.sql"))
        .execute(&mut *tx)
        .await?;
    sqlx::raw_sql(include_str!("../sql/simulation.sql"))
        .execute(&mut *tx)
        .await?;
    tx.commit().await?;
    Ok(())
}

pub fn authority(value: Option<&MatchAuthority>) -> Result<&MatchAuthority> {
    value
        .filter(|a| {
            a.solar_system_id > 0
                && !a.match_id.is_empty()
                && a.epoch > 0
                && a.epoch <= i64::MAX as u64
        })
        .ok_or_else(|| Error::new(Code::InvalidArgument, "valid match authority required"))
}

pub fn validate_command(req: &ApplyCommandRequest) -> Result<()> {
    authority(req.authority.as_ref())?;
    if req.command_id.len() != 16 || req.command.is_none() {
        return Err(Error::new(
            Code::InvalidArgument,
            "expected 16-byte command ID and one command",
        ));
    }
    Ok(())
}

pub fn check_route(
    row: &sqlx::postgres::PgRow,
    owner: &MatchAuthority,
    worker: Option<&str>,
) -> Result<()> {
    if row.get::<bool, _>("retired")
        || row.get::<i64, _>("solar_system_id") != owner.solar_system_id
        || row.get::<i64, _>("epoch") != owner.epoch as i64
        || worker.is_some_and(|id| row.get::<&str, _>("worker_id") != id)
    {
        return Err(Error::new(
            Code::FailedPrecondition,
            "stale match authority, resolve placement again",
        ));
    }
    if row.get("recovering") {
        return Err(Error::new(Code::Unavailable, "match is recovering"));
    }
    Ok(())
}

const MATCH_FIELDS: &str = "SELECT solar_system_id, epoch, worker_id, retired, recovering, tick FROM destiny_matches WHERE match_id=$1";

pub async fn route(pool: &PgPool, owner: &MatchAuthority, worker: Option<&str>) -> Result<i64> {
    let row = sqlx::query(MATCH_FIELDS)
        .bind(&owner.match_id)
        .fetch_optional(pool)
        .await?
        .ok_or_else(|| Error::new(Code::NotFound, "unknown match"))?;
    check_route(&row, owner, worker)?;
    Ok(row.get("tick"))
}

#[derive(Clone)]
pub struct Simulation {
    pub pool: PgPool,
    pub worker: String,
}

fn stored_receipt(row: &sqlx::postgres::PgRow) -> Result<ApplyCommandResponse> {
    if let Some(Json(error)) = row.get::<Option<Json<Error>>, _>("rejection") {
        return Err(error);
    }
    let bytes: Vec<u8> = row.get("response");
    ApplyCommandResponse::decode(bytes.as_slice())
        .map_err(|_| Error::new(Code::Internal, "invalid stored receipt"))
}

impl Simulation {
    pub async fn apply(
        &self,
        principal: &str,
        req: ApplyCommandRequest,
    ) -> Result<ApplyCommandResponse> {
        if let Some(result) = self.admit(principal, &req).await? {
            return Ok(result);
        }
        let owner = authority(req.authority.as_ref())?;
        let wait = async {
            loop {
                if let Some(receipt) = self.receipt(principal, &req).await? {
                    return Ok(receipt);
                }
                route(&self.pool, owner, Some(&self.worker)).await?;
                tokio::time::sleep(Duration::from_millis(40)).await;
            }
        };
        tokio::time::timeout(Duration::from_secs(60), wait)
            .await
            .map_err(|_| {
                Error::new(
                    Code::DeadlineExceeded,
                    "command admitted, retry with the same ID",
                )
            })?
    }

    pub async fn receipt(
        &self,
        principal: &str,
        req: &ApplyCommandRequest,
    ) -> Result<Option<ApplyCommandResponse>> {
        let owner = authority(req.authority.as_ref())?;
        sqlx::query("SELECT response,rejection FROM destiny_receipts WHERE match_id=$1 AND principal=$2 AND command_id=$3")
            .bind(&owner.match_id).bind(principal).bind(&req.command_id).fetch_optional(&self.pool).await?
            .as_ref().map(stored_receipt).transpose()
    }

    pub async fn admit(
        &self,
        principal: &str,
        req: &ApplyCommandRequest,
    ) -> Result<Option<ApplyCommandResponse>> {
        validate_command(req)?;
        let owner = authority(req.authority.as_ref())?;
        let mut tx = self.pool.begin().await?;
        let row = sqlx::query(&format!("{MATCH_FIELDS} FOR UPDATE"))
            .bind(&owner.match_id)
            .fetch_optional(&mut *tx)
            .await?
            .ok_or_else(|| Error::new(Code::NotFound, "unknown match"))?;
        check_route(&row, owner, Some(&self.worker))?;
        let mut canonical = req.clone();
        canonical.authority = None;
        let bytes = canonical.encode_to_vec();
        let receipt_sql = "SELECT request, response, rejection FROM destiny_receipts WHERE match_id=$1 AND principal=$2 AND command_id=$3";
        let receipt = sqlx::query(receipt_sql)
            .bind(&owner.match_id)
            .bind(principal)
            .bind(&req.command_id)
            .fetch_optional(&mut *tx)
            .await?;
        let pending: Option<Vec<u8>> = sqlx::query_scalar("SELECT request FROM destiny_pending WHERE match_id=$1 AND principal=$2 AND command_id=$3")
            .bind(&owner.match_id).bind(principal).bind(&req.command_id).fetch_optional(&mut *tx).await?;
        if let Some(original) = receipt
            .as_ref()
            .map(|r| r.get::<&[u8], _>("request"))
            .or(pending.as_deref())
        {
            if original != bytes {
                return Err(Error::new(
                    Code::AlreadyExists,
                    "command ID reused with different input",
                ));
            }
            if let Some(row) = receipt {
                return stored_receipt(&row).map(Some);
            }
        } else {
            if let Some(Command::Spawn(spawn)) = &req.command {
                let bound: bool = sqlx::query_scalar("SELECT EXISTS(SELECT 1 FROM destiny_affinities WHERE match_id=$1 AND affinity_key=$2)")
                    .bind(&owner.match_id).bind(&spawn.affinity_key).fetch_one(&mut *tx).await?;
                if !bound {
                    return Err(Error::new(
                        Code::FailedPrecondition,
                        "affinity is not admitted to this match",
                    ));
                }
            }
            let queued: i64 =
                sqlx::query_scalar("SELECT count(*) FROM destiny_pending WHERE match_id=$1")
                    .bind(&owner.match_id)
                    .fetch_one(&mut *tx)
                    .await?;
            if queued >= 4096 {
                return Err(Error::new(Code::ResourceExhausted, "command queue is full"));
            }
            sqlx::query("INSERT INTO destiny_pending(match_id,principal,command_id,request) VALUES($1,$2,$3,$4)")
                .bind(&owner.match_id).bind(principal).bind(&req.command_id).bind(bytes).execute(&mut *tx).await?;
        }
        tx.commit().await?;
        Ok(None)
    }
}

pub struct Driver {
    native_path: PathBuf,
    default_interval: u32,
    engine: Option<(String, i64, Native)>,
    pub interval: u32,
}

impl Driver {
    pub fn new(native_path: PathBuf, interval: u32) -> Self {
        Self {
            native_path,
            default_interval: interval,
            engine: None,
            interval,
        }
    }

    /// Take the cache out before touching the native park. Every error, including
    /// an ambiguous COMMIT, drops it. The next tick restores from the durable log.
    pub async fn step(&mut self, simulation: &Simulation) -> Result<()> {
        let mut tx = simulation.pool.begin().await?;
        let row = sqlx::query("SELECT match_id, solar_system_id, epoch, tick, recovering FROM destiny_matches WHERE worker_id=$1 AND NOT retired FOR UPDATE")
            .bind(&simulation.worker).fetch_optional(&mut *tx).await?;
        let Some(row) = row else {
            self.engine = None;
            return Ok(());
        };
        let id: String = row.get("match_id");
        let system: i64 = row.get("solar_system_id");
        let epoch: i64 = row.get("epoch");
        let tick: i64 = row.get("tick");
        let mut engine = match self.engine.take() {
            Some((cached_id, cached_epoch, engine))
                if cached_id == id && cached_epoch == epoch && engine.tick == tick as u64 =>
            {
                engine
            }
            _ => {
                let interval: Option<i32> = sqlx::query_scalar(
                    "SELECT tick_interval_ms FROM destiny_ticks WHERE match_id=$1 AND tick=0",
                )
                .bind(&id)
                .fetch_optional(&mut *tx)
                .await?;
                self.interval = interval.map_or(self.default_interval, |v| v as u32);
                restore(&self.native_path, &mut tx, &id, system, self.interval, tick).await?
            }
        };
        if row.get("recovering") {
            sqlx::query("INSERT INTO destiny_epoch_starts(match_id,epoch,first_tick) VALUES ($1,$2,$3) ON CONFLICT DO NOTHING")
                .bind(&id).bind(epoch).bind(tick).execute(&mut *tx).await?;
            sqlx::query("UPDATE destiny_matches SET recovering=false WHERE match_id=$1")
                .bind(&id)
                .execute(&mut *tx)
                .await?;
        } else {
            let owner = MatchAuthority {
                match_id: id.clone(),
                solar_system_id: system,
                epoch: epoch as u64,
            };
            let rows = sqlx::query("SELECT sequence,principal,command_id,request FROM destiny_pending WHERE match_id=$1 ORDER BY sequence LIMIT 256")
                .bind(&id).fetch_all(&mut *tx).await?;
            let mut requests = Vec::with_capacity(rows.len());
            for row in &rows {
                let mut req = ApplyCommandRequest::decode(row.get::<&[u8], _>("request"))
                    .map_err(|_| Error::new(Code::Internal, "corrupt admitted command"))?;
                req.authority = Some(owner.clone());
                requests.push(req);
            }
            let frame = engine.advance(&requests).await?;
            let mut index = 0;
            for (row, outcome) in rows.iter().zip(&frame.outcomes) {
                let (response, rejection) = match outcome {
                    Outcome::Applied { ball } => {
                        let response = ApplyCommandResponse {
                            committed_by: Some(owner.clone()),
                            command_id: row.get("command_id"),
                            ball: Some(*ball),
                            committed_tick: frame.tick,
                            command_index: index,
                        };
                        index += 1;
                        (Some(response.encode_to_vec()), None)
                    }
                    Outcome::Rejected(e) => (None, Some(Json(e))),
                };
                sqlx::query("INSERT INTO destiny_receipts(match_id,principal,command_id,request,response,rejection) VALUES($1,$2,$3,$4,$5,$6)")
                    .bind(&id).bind(row.get::<&str, _>("principal")).bind(row.get::<&[u8], _>("command_id"))
                    .bind(row.get::<&[u8], _>("request")).bind(response).bind(rejection).execute(&mut *tx).await?;
            }
            if let Some(last) = rows.last() {
                sqlx::query("DELETE FROM destiny_pending WHERE match_id=$1 AND sequence <= $2")
                    .bind(&id)
                    .bind(last.get::<i64, _>("sequence"))
                    .execute(&mut *tx)
                    .await?;
            }
            persist(&mut tx, &id, self.interval, &requests, &frame).await?;
            sqlx::query("UPDATE destiny_matches SET tick=$2, live_balls=$3 WHERE match_id=$1")
                .bind(&id)
                .bind(frame.tick as i64)
                .bind(frame.live_ball_count as i64)
                .execute(&mut *tx)
                .await?;
        }
        tx.commit().await?;
        self.engine = Some((id, epoch, engine));
        Ok(())
    }
}

async fn persist(
    tx: &mut Transaction<'_, Postgres>,
    id: &str,
    interval: u32,
    requests: &[ApplyCommandRequest],
    frame: &Frame,
) -> Result<()> {
    sqlx::query("INSERT INTO destiny_ticks(match_id,tick,tick_interval_ms,commands,frame) VALUES ($1,$2,$3,$4,$5)")
        .bind(id).bind(frame.tick as i64).bind(interval as i32).bind(Json(requests)).bind(Json(frame)).execute(&mut **tx).await?;
    Ok(())
}

async fn restore(
    path: &Path,
    tx: &mut Transaction<'_, Postgres>,
    id: &str,
    system: i64,
    interval: u32,
    tick: i64,
) -> Result<Native> {
    let (mut native, initial) = Native::start(path, system, interval).await?;
    let initialized: bool = sqlx::query_scalar(
        "SELECT EXISTS(SELECT 1 FROM destiny_ticks WHERE match_id=$1 AND tick=0)",
    )
    .bind(id)
    .fetch_one(&mut **tx)
    .await?;
    if !initialized {
        if tick != 0 {
            return Err(Error::new(Code::Internal, "missing initial state"));
        }
        persist(tx, id, interval, &[], &initial).await?;
    }
    // Read one frame at a time so long-running matches can recover in bounded memory.
    for index in 1..=tick {
        let row =
            sqlx::query("SELECT commands,frame FROM destiny_ticks WHERE match_id=$1 AND tick=$2")
                .bind(id)
                .bind(index)
                .fetch_one(&mut **tx)
                .await?;
        let Json(requests) = row.get::<Json<Vec<ApplyCommandRequest>>, _>("commands");
        let Json(expected) = row.get::<Json<Frame>, _>("frame");
        if native.advance(&requests).await? != expected {
            return Err(Error::new(
                Code::FailedPrecondition,
                format!("native replay diverged at tick {index}"),
            ));
        }
    }
    Ok(native)
}
