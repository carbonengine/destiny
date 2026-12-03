use crate::agones::{Agones, GameServer};
use crate::error::{Code, Error, Result};
use crate::pb::{
    MatchAuthority, PlaceTogetherRequest, PlaceTogetherResponse, Placement, RelocateMatchRequest,
    RelocateMatchResponse, ResolvePlacementRequest, ResolvePlacementResponse, RetireMatchRequest,
    RetireMatchResponse, ServiceEndpoint,
};
use reqwest::Url;
use sqlx::{PgPool, Postgres, Transaction};
use std::collections::{BTreeSet, HashMap};
use std::time::Duration;
use tokio::time::{sleep, Instant};
use uuid::Uuid;

const RECOVERY_WAIT: Duration = Duration::from_secs(15);
const RECOVERY_POLL: Duration = Duration::from_millis(100);
const ORPHAN_GRACE: Duration = Duration::from_secs(300);
const SIMULATION_HTTP_PORT: u16 = 8081;
const REPLICATION_HTTP_PORT: u16 = 8080;

#[derive(Clone)]
pub struct Matchmaker {
    pool: PgPool,
    agones: Agones,
    replication_target: String,
    replication_http_target: Option<String>,
}

// Keep the full persisted tuple together when locking, resolving, or comparing
// ownership. Only a live, restored tuple may be returned as a Placement.
type MatchRow = (
    String,
    i64,
    i64,
    String,
    String,
    String,
    Option<String>,
    bool,
    bool,
    i64,
);
const MATCH_COLUMNS: &str =
    "match_id, solar_system_id, epoch, worker_id, worker_uid, simulation_target, simulation_http_target, recovering, retired, live_balls";

struct Match {
    authority: MatchAuthority,
    worker_id: String,
    worker_uid: String,
    simulation_target: String,
    simulation_http_target: Option<String>,
    recovering: bool,
    retired: bool,
    live_balls: i64,
}

impl From<MatchRow> for Match {
    fn from(row: MatchRow) -> Self {
        let (
            match_id,
            solar_system_id,
            epoch,
            worker_id,
            worker_uid,
            simulation_target,
            simulation_http_target,
            recovering,
            retired,
            live_balls,
        ) = row;
        Self {
            authority: MatchAuthority {
                match_id,
                solar_system_id,
                epoch: epoch as u64,
            },
            worker_id,
            worker_uid,
            simulation_target,
            simulation_http_target,
            recovering,
            retired,
            live_balls,
        }
    }
}

impl Matchmaker {
    pub fn new(pool: PgPool, agones: Agones, replication_target: String) -> Self {
        Self {
            pool,
            agones,
            replication_target,
            replication_http_target: None,
        }
    }

    pub fn with_replication_http_target(mut self, origin: &str) -> Result<Self> {
        self.replication_http_target = Some(http_origin(origin, None)?);
        Ok(self)
    }

    pub async fn place_together(
        &self,
        request: PlaceTogetherRequest,
    ) -> Result<PlaceTogetherResponse> {
        let solar = request.solar_system_id;
        validate_solar(solar)?;
        let mut keys = BTreeSet::new();
        for key in request.affinity_keys {
            validate_key(&key)?;
            keys.insert(key);
        }
        if keys.is_empty() {
            return Err(Error::new(
                Code::InvalidArgument,
                "at least one affinity key is required",
            ));
        }
        let keys: Vec<String> = keys.into_iter().collect();

        loop {
            let mut tx = self.pool.begin().await?;
            lock_solar(&mut tx, solar).await?;
            let matches: Vec<String> = sqlx::query_scalar(
                "SELECT DISTINCT match_id FROM destiny_affinities
                 WHERE solar_system_id = $1 AND affinity_key = ANY($2) LIMIT 2",
            )
            .bind(solar)
            .bind(&keys)
            .fetch_all(&mut *tx)
            .await?;
            let authority = match matches.as_slice() {
                [id] => locked_match(&mut tx, id).await?.authority,
                [] => {
                    let operation = "place";
                    let Some(token) = allocation_token(&mut tx, solar, operation).await? else {
                        // Persist the token before contacting Kubernetes. Any
                        // matchmaker can recover the same allocation on retry.
                        tx.commit().await?;
                        continue;
                    };
                    let worker = self.agones.allocate(solar, &token).await?;
                    let match_id = Uuid::new_v4().to_string();
                    sqlx::query(
                        "INSERT INTO destiny_matches
                           (match_id, solar_system_id, epoch, worker_id, worker_uid, simulation_target, simulation_http_target)
                         VALUES ($1, $2, 1, $3, $4, $5, $6)",
                    )
                    .bind(&match_id)
                    .bind(solar)
                    .bind(worker.id)
                    .bind(worker.uid)
                    .bind(worker.target)
                    .bind(worker.http_target)
                    .execute(&mut *tx)
                    .await?;
                    finish_allocation(&mut tx, solar, operation).await?;
                    MatchAuthority {
                        match_id,
                        solar_system_id: solar,
                        epoch: 1,
                    }
                }
                _ => {
                    return Err(Error::new(
                        Code::FailedPrecondition,
                        "the requested affinities belong to different matches",
                    ))
                }
            };
            sqlx::query(
                "INSERT INTO destiny_affinities (solar_system_id, affinity_key, match_id)
                 SELECT $1, key, $3 FROM unnest($2::text[]) AS key
                 ON CONFLICT (solar_system_id, affinity_key) DO NOTHING",
            )
            .bind(solar)
            .bind(&keys)
            .bind(&authority.match_id)
            .execute(&mut *tx)
            .await?;
            tx.commit().await?;
            return Ok(PlaceTogetherResponse {
                placement: Some(self.wait_for_recovery(&authority.match_id, None).await?),
            });
        }
    }

    pub async fn resolve_placement(
        &self,
        request: ResolvePlacementRequest,
    ) -> Result<ResolvePlacementResponse> {
        validate_solar(request.solar_system_id)?;
        validate_key(&request.affinity_key)?;
        let sql = format!(
            "SELECT {MATCH_COLUMNS} FROM destiny_matches WHERE match_id = (
                 SELECT match_id FROM destiny_affinities
                 WHERE solar_system_id = $1 AND affinity_key = $2
             ) AND NOT retired"
        );
        let found = sqlx::query_as::<_, MatchRow>(&sql)
            .bind(request.solar_system_id)
            .bind(request.affinity_key)
            .fetch_optional(&self.pool)
            .await?
            .map(Match::from)
            .ok_or_else(|| Error::new(Code::NotFound, "affinity is not bound to a live match"))?;
        Ok(ResolvePlacementResponse {
            placement: Some(self.placement(found)?),
        })
    }

    pub async fn relocate_match(
        &self,
        request: RelocateMatchRequest,
    ) -> Result<RelocateMatchResponse> {
        let authority = require_authority(request.expected_authority)?;
        let replacement = self.assign_relocation(&authority).await?;
        Ok(RelocateMatchResponse {
            placement: Some(
                self.wait_for_recovery(&replacement.match_id, Some(replacement.epoch))
                    .await?,
            ),
        })
    }

    async fn assign_relocation(&self, expected: &MatchAuthority) -> Result<MatchAuthority> {
        let solar = expected.solar_system_id;
        let epoch = expected
            .epoch
            .checked_add(1)
            .and_then(|epoch| i64::try_from(epoch).ok())
            .ok_or_else(|| {
                Error::new(Code::ResourceExhausted, "match ownership epoch exhausted")
            })?;
        let operation = format!("relocate:{}:{}", expected.match_id, expected.epoch);
        loop {
            let mut tx = self.pool.begin().await?;
            lock_solar(&mut tx, solar).await?;
            let match_state = locked_match(&mut tx, &expected.match_id).await?;
            check_expected(&match_state, expected)?;
            if match_state.retired {
                return Err(Error::new(Code::FailedPrecondition, "match is retired"));
            }
            let Some(token) = allocation_token(&mut tx, solar, &operation).await? else {
                tx.commit().await?;
                continue;
            };
            let worker = self.agones.allocate(solar, &token).await?;
            if worker.id == match_state.worker_id {
                return Err(Error::new(
                    Code::Unavailable,
                    "Agones returned the current owner for relocation",
                ));
            }
            sqlx::query(
                "UPDATE destiny_matches
                 SET epoch = $2, worker_id = $3, worker_uid = $4, simulation_target = $5,
                     simulation_http_target = $6, recovering = TRUE
                 WHERE match_id = $1",
            )
            .bind(&expected.match_id)
            .bind(epoch)
            .bind(worker.id)
            .bind(worker.uid)
            .bind(worker.target)
            .bind(worker.http_target)
            .execute(&mut *tx)
            .await?;
            schedule_shutdown(&mut tx, &match_state.worker_id, &match_state.worker_uid).await?;
            finish_allocation(&mut tx, solar, &operation).await?;
            tx.commit().await?;
            return Ok(MatchAuthority {
                epoch: epoch as u64,
                ..expected.clone()
            });
        }
    }

    pub async fn retire_match(&self, request: RetireMatchRequest) -> Result<RetireMatchResponse> {
        let authority = require_authority(request.authority)?;
        let mut tx = self.pool.begin().await?;
        lock_solar(&mut tx, authority.solar_system_id).await?;
        let found = locked_match(&mut tx, &authority.match_id).await?;
        check_expected(&found, &authority)?;
        if found.retired {
            return Ok(RetireMatchResponse {});
        }
        let pending: bool =
            sqlx::query_scalar("SELECT EXISTS(SELECT 1 FROM destiny_pending WHERE match_id = $1)")
                .bind(&authority.match_id)
                .fetch_one(&mut *tx)
                .await?;
        if found.live_balls > 0 || pending {
            return Err(Error::new(
                Code::FailedPrecondition,
                "match still has live balls or admitted commands",
            ));
        }
        sqlx::query(
            "UPDATE destiny_matches SET retired = TRUE, recovering = FALSE WHERE match_id = $1",
        )
        .bind(&authority.match_id)
        .execute(&mut *tx)
        .await?;
        sqlx::query("DELETE FROM destiny_affinities WHERE match_id = $1")
            .bind(&authority.match_id)
            .execute(&mut *tx)
            .await?;
        schedule_shutdown(&mut tx, &found.worker_id, &found.worker_uid).await?;
        tx.commit().await?;
        Ok(RetireMatchResponse {})
    }

    /// Reclaim fenced or orphaned allocations and move matches whose entire
    /// GameServer has failed. Multiple matchmakers can reconcile concurrently.
    pub async fn reconcile(&self) -> Result<()> {
        let shutdowns: Vec<(String, String)> = sqlx::query_as(
            "SELECT worker_id, worker_uid FROM destiny_worker_shutdowns
             WHERE queued_at < now() - interval '30 seconds' ORDER BY queued_at LIMIT 100",
        )
        .fetch_all(&self.pool)
        .await?;
        for (worker, uid) in shutdowns {
            if let Err(error) = self.agones.delete(&worker, &uid).await {
                tracing::warn!(worker, %error, "could not reap fenced Destiny worker");
                continue;
            }
            sqlx::query(
                "DELETE FROM destiny_worker_shutdowns WHERE worker_id = $1 AND worker_uid = $2",
            )
            .bind(worker)
            .bind(uid)
            .execute(&self.pool)
            .await?;
        }

        let servers = self.agones.managed_game_servers().await?;
        let live_workers: HashMap<_, _> = servers
            .iter()
            .filter(|server| server.allocated())
            .map(|server| (server.id(), server.uid()))
            .collect();
        let sql = format!(
            "SELECT {MATCH_COLUMNS} FROM destiny_matches WHERE NOT retired AND worker_uid <> ''"
        );
        let matches = sqlx::query_as::<_, MatchRow>(&sql)
            .fetch_all(&self.pool)
            .await?;
        for current in matches.into_iter().map(Match::from) {
            if live_workers.get(current.worker_id.as_str()) == Some(&current.worker_uid.as_str()) {
                continue;
            }
            // Confirm against a fresh read: the match could have been placed
            // after the list above was returned.
            if self
                .agones
                .game_server(&current.worker_id)
                .await?
                .is_some_and(|server| server.uid() == current.worker_uid && server.allocated())
            {
                continue;
            }
            if let Err(error) = self.assign_relocation(&current.authority).await {
                tracing::warn!(match_id = current.authority.match_id, %error, "could not relocate failed Destiny worker");
            }
        }
        for server in &servers {
            if server.old_enough_to_clean_up(ORPHAN_GRACE) {
                self.reclaim_if_orphaned(server).await?;
            }
        }
        sqlx::query(
            "DELETE FROM destiny_allocation_intents WHERE created_at < now() - interval '1 day'",
        )
        .execute(&self.pool)
        .await?;
        Ok(())
    }

    async fn reclaim_if_orphaned(&self, server: &GameServer) -> Result<()> {
        let (Some(solar), Some(token)) = (server.solar_system(), server.allocation_token()) else {
            return Ok(());
        };
        let mut tx = self.pool.begin().await?;
        lock_solar(&mut tx, solar).await?;
        let assigned: bool = sqlx::query_scalar(
            "SELECT EXISTS(SELECT 1 FROM destiny_matches WHERE worker_id = $1 AND NOT retired)",
        )
        .bind(server.id())
        .fetch_one(&mut *tx)
        .await?;
        if !assigned {
            sqlx::query(
                "DELETE FROM destiny_allocation_intents WHERE solar_system_id = $1 AND token = $2",
            )
            .bind(solar)
            .bind(token)
            .execute(&mut *tx)
            .await?;
            schedule_shutdown(&mut tx, server.id(), server.uid()).await?;
            tx.commit().await?;
        }
        Ok(())
    }

    fn placement(&self, found: Match) -> Result<Placement> {
        if found.retired {
            return Err(Error::new(Code::FailedPrecondition, "match is retired"));
        }
        if found.recovering {
            return Err(Error::new(
                Code::Unavailable,
                "match is restoring committed state",
            ));
        }
        // Existing matches created before HTTP origins were persisted use the
        // original listener default until their next GameServer allocation.
        let simulation_http = match found.simulation_http_target {
            Some(origin) => origin,
            None => http_origin(&found.simulation_target, Some(SIMULATION_HTTP_PORT))?,
        };
        let replication_http = match &self.replication_http_target {
            Some(origin) => origin.clone(),
            None => http_origin(&self.replication_target, Some(REPLICATION_HTTP_PORT))?,
        };
        let simulation_endpoints = service_endpoints(&found.simulation_target, simulation_http);
        let replication_endpoints = service_endpoints(&self.replication_target, replication_http);
        Ok(Placement {
            authority: Some(found.authority),
            simulation_target: found.simulation_target,
            replication_target: self.replication_target.clone(),
            simulation_endpoints,
            replication_endpoints,
        })
    }

    async fn wait_for_recovery(
        &self,
        match_id: &str,
        expected_epoch: Option<u64>,
    ) -> Result<Placement> {
        let deadline = Instant::now() + RECOVERY_WAIT;
        let sql = format!("SELECT {MATCH_COLUMNS} FROM destiny_matches WHERE match_id = $1");
        loop {
            let found = Match::from(
                sqlx::query_as::<_, MatchRow>(&sql)
                    .bind(match_id)
                    .fetch_one(&self.pool)
                    .await?,
            );
            if expected_epoch.is_some_and(|epoch| found.authority.epoch != epoch) {
                return Err(Error::new(
                    Code::FailedPrecondition,
                    "match authority has changed",
                ));
            }
            if !found.recovering || found.retired || Instant::now() >= deadline {
                return self.placement(found);
            }
            sleep(RECOVERY_POLL).await;
        }
    }
}

fn service_endpoints(grpc: &str, http: String) -> Vec<ServiceEndpoint> {
    vec![
        ServiceEndpoint {
            binding: "grpc".into(),
            uri: grpc.into(),
        },
        ServiceEndpoint {
            binding: "http-protojson".into(),
            uri: http,
        },
    ]
}

fn http_origin(target: &str, port: Option<u16>) -> Result<String> {
    let invalid = || Error::new(Code::Internal, "service target must be an HTTP origin");
    let mut origin = Url::parse(target).map_err(|_| invalid())?;
    if !matches!(origin.scheme(), "http" | "https")
        || origin.host().is_none()
        || !origin.username().is_empty()
        || origin.password().is_some()
        || origin.path() != "/"
        || origin.query().is_some()
        || origin.fragment().is_some()
    {
        return Err(invalid());
    }
    if let Some(port) = port {
        origin.set_port(Some(port)).map_err(|_| invalid())?;
    }
    Ok(origin.origin().ascii_serialization())
}

async fn lock_solar(tx: &mut Transaction<'_, Postgres>, solar: i64) -> Result<()> {
    sqlx::query("SELECT pg_advisory_xact_lock($1)")
        .bind(solar)
        .execute(&mut **tx)
        .await?;
    Ok(())
}

async fn locked_match(tx: &mut Transaction<'_, Postgres>, match_id: &str) -> Result<Match> {
    let sql = format!("SELECT {MATCH_COLUMNS} FROM destiny_matches WHERE match_id = $1 FOR UPDATE");
    sqlx::query_as::<_, MatchRow>(&sql)
        .bind(match_id)
        .fetch_optional(&mut **tx)
        .await?
        .map(Match::from)
        .ok_or_else(|| Error::new(Code::NotFound, "match does not exist"))
}

async fn allocation_token(
    tx: &mut Transaction<'_, Postgres>,
    solar: i64,
    operation: &str,
) -> Result<Option<String>> {
    let existing = sqlx::query_scalar(
        "SELECT token FROM destiny_allocation_intents WHERE solar_system_id = $1 AND operation = $2 FOR UPDATE",
    )
    .bind(solar)
    .bind(operation)
    .fetch_optional(&mut **tx)
    .await?;
    if existing.is_none() {
        sqlx::query("INSERT INTO destiny_allocation_intents (solar_system_id, operation, token) VALUES ($1, $2, $3)")
            .bind(solar)
            .bind(operation)
            .bind(Uuid::new_v4().to_string())
            .execute(&mut **tx)
            .await?;
    }
    Ok(existing)
}

async fn finish_allocation(
    tx: &mut Transaction<'_, Postgres>,
    solar: i64,
    operation: &str,
) -> Result<()> {
    sqlx::query(
        "DELETE FROM destiny_allocation_intents WHERE solar_system_id = $1 AND operation = $2",
    )
    .bind(solar)
    .bind(operation)
    .execute(&mut **tx)
    .await?;
    Ok(())
}

async fn schedule_shutdown(
    tx: &mut Transaction<'_, Postgres>,
    worker: &str,
    uid: &str,
) -> Result<()> {
    sqlx::query(
        "INSERT INTO destiny_worker_shutdowns (worker_id, worker_uid)
         VALUES ($1, $2) ON CONFLICT (worker_id) DO NOTHING",
    )
    .bind(worker)
    .bind(uid)
    .execute(&mut **tx)
    .await?;
    Ok(())
}

fn validate_solar(solar: i64) -> Result<()> {
    if solar <= 0 {
        return Err(Error::new(
            Code::InvalidArgument,
            "solar system ID must be positive",
        ));
    }
    Ok(())
}

fn validate_key(key: &str) -> Result<()> {
    if key.is_empty() || key.len() > 1024 || key.contains('\0') {
        return Err(Error::new(
            Code::InvalidArgument,
            "affinity key must contain 1–1024 bytes and no NUL",
        ));
    }
    Ok(())
}

fn require_authority(authority: Option<MatchAuthority>) -> Result<MatchAuthority> {
    let authority = authority
        .ok_or_else(|| Error::new(Code::InvalidArgument, "match authority is required"))?;
    validate_solar(authority.solar_system_id)?;
    if authority.epoch == 0
        || authority.epoch > i64::MAX as u64
        || authority.match_id.is_empty()
        || authority.match_id.contains('\0')
    {
        return Err(Error::new(
            Code::InvalidArgument,
            "match authority is invalid",
        ));
    }
    Ok(authority)
}

fn check_expected(found: &Match, expected: &MatchAuthority) -> Result<()> {
    if found.authority != *expected {
        return Err(Error::new(
            Code::FailedPrecondition,
            "match authority has changed",
        ));
    }
    Ok(())
}
