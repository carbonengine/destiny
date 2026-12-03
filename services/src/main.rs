use anyhow::{anyhow, Context, Result};
use destiny_server::{
    agones::{Agones, Sdk},
    carbon::Carbon,
    engine::Native,
    error::Error,
    matchmaking::Matchmaker,
    pb::{
        matchmaking_service_server::MatchmakingServiceServer,
        replication_service_server::ReplicationServiceServer,
        simulation_service_server::SimulationServiceServer,
    },
    shadow::{Shadow, Step},
    simulation::{migrate, Driver, Simulation},
    transport::{http_rpc, Api, Role},
};
use serde_json::Value;
use sqlx::postgres::PgPoolOptions;
use std::{
    env,
    net::IpAddr,
    path::{Path, PathBuf},
    sync::{
        atomic::{AtomicBool, Ordering},
        Arc,
    },
    time::Duration,
};
use summer::{
    event::{AppEventSubscriber, ServerProtocol, ServerStartedEvent},
    App,
};
use summer_grpc::{GrpcConfigurator, GrpcPlugin};
use summer_web::{
    axum::{
        extract::State,
        http::StatusCode,
        routing::{get, post},
        Json,
    },
    Router, WebConfigurator, WebPlugin,
};
use tokio::{
    sync::Mutex,
    time::{sleep, Instant},
};

fn setting(name: &str, fallback: &str) -> String {
    env::var(name).unwrap_or_else(|_| fallback.into())
}

async fn shadow_step(
    State(shadow): State<Arc<Mutex<Shadow>>>,
    Json(step): Json<Step>,
) -> Result<Json<Value>, Error> {
    shadow.lock().await.step(step).await.map(Json)
}

async fn sidecar() -> Result<(Sdk, String)> {
    let sdk = Sdk::from_env()?;
    let start = Instant::now();
    loop {
        match sdk.get_game_server().await {
            Ok(gs) if gs.state == "Allocated" => {
                sdk.shutdown().await?;
                anyhow::bail!("allocated worker restarted, requested replacement with a new epoch");
            }
            Ok(gs) if !gs.name.is_empty() => return Ok((sdk, gs.name)),
            Err(e) if start.elapsed() >= Duration::from_secs(60) => return Err(e.into()),
            _ => sleep(Duration::from_millis(250)).await,
        }
    }
}

async fn worker(
    sim: Simulation,
    sdk: Sdk,
    mut driver: Driver,
    ready: Arc<AtomicBool>,
) -> Result<()> {
    sdk.ready().await?;
    ready.store(true, Ordering::Release);
    // Keep sidecar heartbeats independent of slow ticks and journal recovery.
    let health = sdk.clone();
    let heartbeat = tokio::spawn(async move {
        loop {
            if let Err(e) = health.health().await {
                tracing::warn!(error=%e, "Agones heartbeat failed");
            }
            sleep(Duration::from_secs(2)).await;
        }
    });
    loop {
        let began = Instant::now();
        let shutting_down: bool = sqlx::query_scalar(
            "SELECT EXISTS(SELECT 1 FROM destiny_worker_shutdowns WHERE worker_id=$1)",
        )
        .bind(&sim.worker)
        .fetch_one(&sim.pool)
        .await?;
        if shutting_down {
            break;
        }
        match driver.step(&sim).await {
            Ok(()) => ready.store(true, Ordering::Release),
            Err(e) => {
                ready.store(false, Ordering::Release);
                tracing::error!(error=%e, "tick withheld");
            }
        }
        tokio::time::sleep_until(began + Duration::from_millis(driver.interval as u64)).await;
    }
    ready.store(false, Ordering::Release);
    heartbeat.abort();
    sdk.shutdown().await?;
    Ok(())
}

#[tokio::main]
async fn main() -> Result<()> {
    let name = env::var("DESTINY_ROLE")
        .context("set DESTINY_ROLE to matchmaker, simulation, replication or shadow")?;
    let shadow_mode = name == "shadow";
    let bind: IpAddr = setting(
        "DESTINY_BIND",
        if shadow_mode { "127.0.0.1" } else { "0.0.0.0" },
    )
    .parse()?;
    let http: u16 = setting(
        "DESTINY_HTTP_PORT",
        if name == "simulation" { "8081" } else { "8080" },
    )
    .parse()?;
    let grpc: u16 = setting("DESTINY_GRPC_PORT", "50051").parse()?;
    anyhow::ensure!(
        http != 0 && grpc != 0 && (shadow_mode || http != grpc),
        "invalid listener ports"
    );
    let interval: u32 = setting("DESTINY_TICK_INTERVAL_MS", "1000").parse()?;
    anyhow::ensure!(
        (1..=214748).contains(&interval),
        "invalid native tick interval"
    );
    let native = PathBuf::from(setting(
        "DESTINY_NATIVE_BIN",
        "/opt/destiny-native/bin/destiny-native",
    ));
    let url = env::var("DATABASE_URL").context("DATABASE_URL required")?;
    let ready = Arc::new(AtomicBool::new(false));
    let probe = ready.clone();
    let router = Router::new()
        .route("/livez", get(|| async { StatusCode::NO_CONTENT }))
        .route(
            "/readyz",
            get(move || {
                let probe = probe.clone();
                async move {
                    if probe.load(Ordering::Acquire) {
                        StatusCode::NO_CONTENT
                    } else {
                        StatusCode::SERVICE_UNAVAILABLE
                    }
                }
            }),
        );
    let mut app = App::new();
    let (listener, mut started) = tokio::sync::mpsc::unbounded_channel();
    app.listen_app(move |event: ServerStartedEvent, _| {
        let _ = listener.send(event.protocol);
        std::future::ready(Ok(()))
    });
    app.use_config_str(&format!("[web]\nbinding='{bind}'\nport={http}\ngraceful=true\n[grpc]\nbinding='{bind}'\nport={grpc}\ngraceful=true\n"));
    app.add_plugin(WebPlugin);
    let mut shadow_cleanup = None;
    let mut sim_task = None;
    if shadow_mode {
        Native::start(&native, 1, interval).await?;
        let shadow = Arc::new(Mutex::new(Shadow::new(&url, native).await?));
        let routes = summer_web::axum::Router::<Arc<Mutex<Shadow>>>::new()
            .route("/shadow/v1/step", post(shadow_step))
            .with_state(shadow.clone());
        app.add_router(router.merge(routes));
        shadow_cleanup = Some(shadow);
    } else {
        let auth = Arc::new(Carbon::from_file(Path::new(&env::var(
            "DESTINY_CREDENTIALS_FILE",
        )?))?);
        let pool = PgPoolOptions::new()
            .max_connections(12)
            .connect(&url)
            .await?;
        migrate(&pool).await?;
        let role = match name.as_str() {
            "matchmaker" => {
                let mut matchmaker = Matchmaker::new(
                    pool,
                    Agones::from_env()?,
                    env::var("DESTINY_REPLICATION_TARGET")?,
                );
                if let Ok(origin) = env::var("DESTINY_REPLICATION_HTTP_TARGET") {
                    matchmaker = matchmaker.with_replication_http_target(&origin)?;
                }
                let manager = matchmaker.clone();
                tokio::spawn(async move {
                    loop {
                        if let Err(e) = manager.reconcile().await {
                            tracing::warn!(error=%e, "Agones reconciliation will retry");
                        }
                        sleep(Duration::from_secs(10)).await;
                    }
                });
                Role::Matchmaking(matchmaker)
            }
            "replication" => Role::Replication(pool),
            "simulation" => {
                let (sdk, worker_id) = sidecar().await?;
                Native::start(&native, 1, interval).await?;
                let sim = Simulation {
                    pool,
                    worker: worker_id,
                };
                sim_task = Some((sim.clone(), sdk, Driver::new(native, interval)));
                Role::Simulation(sim)
            }
            _ => return Err(anyhow!("unrecognized DESTINY_ROLE")),
        };
        let api = Api { role, carbon: auth };
        app.add_plugin(GrpcPlugin);
        match &api.role {
            Role::Matchmaking(_) => app.add_service(MatchmakingServiceServer::new(api.clone())),
            Role::Simulation(_) => app.add_service(SimulationServiceServer::new(api.clone())),
            Role::Replication(_) => app.add_service(ReplicationServiceServer::new(api.clone())),
        };
        let routes = summer_web::axum::Router::<Api>::new()
            .route("/rpc/{service}/{method}", post(http_rpc))
            .with_state(api);
        app.add_router(router.merge(routes));
    }
    let serving = async {
        // Summer publishes these events after each successful bind. Another
        // process sharing the Pod network cannot satisfy worker readiness.
        tokio::time::timeout(Duration::from_secs(30), async {
            let (mut web, mut rpc) = (false, shadow_mode);
            while !web || !rpc {
                match started
                    .recv()
                    .await
                    .context("Summer stopped during startup")?
                {
                    ServerProtocol::Http => web = true,
                    ServerProtocol::Grpc => rpc = true,
                }
            }
            Ok::<_, anyhow::Error>(())
        })
        .await
        .context("Summer listeners did not start")??;
        if let Some((sim, sdk, driver)) = sim_task {
            worker(sim, sdk, driver, ready.clone()).await
        } else {
            ready.store(true, Ordering::Release);
            std::future::pending::<Result<()>>().await
        }
    };
    let result = tokio::select! {
        _ = app.run() => if ready.load(Ordering::Acquire) { Ok(()) } else { Err(anyhow!("Summer stopped before service readiness")) },
        result = serving => result,
    };
    if let Some(shadow) = shadow_cleanup {
        shadow.lock().await.close().await?;
    }
    result
}
