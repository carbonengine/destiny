//! A manual clock and private schema around the same admission, native tick
//! transaction and receipt store used on an allocated GameServer.
use crate::{
    engine::{Frame, Outcome},
    error::{Code, Error, Result},
    pb::ApplyCommandRequest,
    simulation::{migrate, Driver, Simulation},
};
use serde::Deserialize;
use serde_json::{json, Value};
use sqlx::{postgres::PgPoolOptions, types::Json, PgPool};
use std::path::PathBuf;
use uuid::Uuid;

#[derive(Deserialize)]
#[serde(tag = "op", rename_all = "lowercase", deny_unknown_fields)]
pub enum Step {
    Reset {
        solar_system_id: String,
        tick_interval_ms: u32,
        #[serde(default = "migration_affinity")]
        affinity_keys: Vec<String>,
    },
    Tick {
        commands: Vec<ApplyCommandRequest>,
    },
}
fn migration_affinity() -> Vec<String> {
    vec!["migration".into()]
}

pub struct Shadow {
    pool: PgPool,
    admin: PgPool,
    schema: String,
    path: PathBuf,
    driver: Option<Driver>,
}

impl Shadow {
    pub async fn new(url: &str, path: PathBuf) -> anyhow::Result<Self> {
        let admin = PgPoolOptions::new().max_connections(1).connect(url).await?;
        let schema = format!("destiny_shadow_{}", Uuid::new_v4().simple());
        sqlx::query(&format!("CREATE SCHEMA {schema}"))
            .execute(&admin)
            .await?;
        let search = schema.clone();
        let pool = PgPoolOptions::new()
            .max_connections(4)
            .after_connect(move |conn, _| {
                let search = search.clone();
                Box::pin(async move {
                    sqlx::query("SELECT set_config('search_path',$1,false)")
                        .bind(search)
                        .execute(conn)
                        .await?;
                    Ok(())
                })
            })
            .connect(url)
            .await?;
        migrate(&pool).await?;
        Ok(Self {
            pool,
            admin,
            schema,
            path,
            driver: None,
        })
    }

    pub async fn close(&mut self) -> anyhow::Result<()> {
        self.driver = None;
        self.pool.close().await;
        sqlx::query(&format!("DROP SCHEMA {} CASCADE", self.schema))
            .execute(&self.admin)
            .await?;
        Ok(())
    }

    pub async fn step(&mut self, step: Step) -> Result<Value> {
        let worker = Simulation {
            pool: self.pool.clone(),
            worker: "shadow".into(),
        };
        match step {
            Step::Reset {
                solar_system_id,
                tick_interval_ms,
                affinity_keys,
            } => {
                let system = solar_system_id
                    .parse::<i64>()
                    .ok()
                    .filter(|n| *n > 0)
                    .ok_or_else(|| Error::new(Code::InvalidArgument, "invalid solar system"))?;
                if !(1..=214748).contains(&tick_interval_ms)
                    || affinity_keys.is_empty()
                    || affinity_keys
                        .iter()
                        .any(|key| key.is_empty() || key.len() > 1024)
                {
                    return Err(Error::new(
                        Code::InvalidArgument,
                        "invalid interval or affinity",
                    ));
                }
                self.driver = None;
                let mut tx = self.pool.begin().await?;
                // This pool resolves exclusively in a fresh, process-private schema.
                sqlx::query("TRUNCATE destiny_matches CASCADE")
                    .execute(&mut *tx)
                    .await?;
                sqlx::query("INSERT INTO destiny_matches(match_id,solar_system_id,epoch,worker_id,simulation_target) VALUES ('shadow',$1,1,'shadow','local')")
                    .bind(system).execute(&mut *tx).await?;
                for key in affinity_keys {
                    sqlx::query("INSERT INTO destiny_affinities(solar_system_id,affinity_key,match_id) VALUES ($1,$2,'shadow') ON CONFLICT DO NOTHING")
                        .bind(system).bind(key).execute(&mut *tx).await?;
                }
                tx.commit().await?;
                let mut driver = Driver::new(self.path.clone(), tick_interval_ms);
                driver.step(&worker).await?;
                self.driver = Some(driver);
                self.output(vec![]).await
            }
            Step::Tick { commands } => {
                let driver = self
                    .driver
                    .as_mut()
                    .ok_or_else(|| Error::new(Code::FailedPrecondition, "reset before replay"))?;
                if commands.len() > 256 {
                    return Err(Error::new(
                        Code::ResourceExhausted,
                        "trace exceeds one admission batch",
                    ));
                }
                let mut admissions = Vec::new();
                for command in &commands {
                    let result = if command
                        .authority
                        .as_ref()
                        .is_some_and(|a| a.match_id != "shadow")
                    {
                        Err(Error::new(
                            Code::FailedPrecondition,
                            "unexpected shadow match",
                        ))
                    } else {
                        worker.admit("shadow", command).await
                    };
                    if let Err(e) = &result {
                        if matches!(e.code, Code::Internal | Code::Unavailable) {
                            return Err(e.clone());
                        }
                    }
                    admissions.push(result);
                }
                driver.step(&worker).await?;
                let mut outcomes = Vec::new();
                for (command, admission) in commands.iter().zip(admissions) {
                    let result = match admission {
                        Ok(None) => worker.receipt("shadow", command).await,
                        other => other,
                    };
                    outcomes.push(match result {
                        Ok(Some(receipt)) => Outcome::Applied {
                            ball: receipt.ball.ok_or_else(|| {
                                Error::new(Code::Internal, "missing receipt ball")
                            })?,
                        },
                        Ok(None) => {
                            return Err(Error::new(
                                Code::Internal,
                                "command absent after committed tick",
                            ))
                        }
                        Err(e) if matches!(e.code, Code::Internal | Code::Unavailable) => {
                            return Err(e)
                        }
                        Err(e) => Outcome::Rejected(e),
                    });
                }
                self.output(outcomes).await
            }
        }
    }

    async fn output(&self, outcomes: Vec<Outcome>) -> Result<Value> {
        let Json(frame): Json<Frame> = sqlx::query_scalar(
            "SELECT frame FROM destiny_ticks WHERE match_id='shadow' ORDER BY tick DESC LIMIT 1",
        )
        .fetch_one(&self.pool)
        .await?;
        Ok(
            json!({"tick":frame.tick.to_string(),"live_ball_count":frame.live_ball_count.to_string(),"outcomes":outcomes,"records":frame.records}),
        )
    }
}
