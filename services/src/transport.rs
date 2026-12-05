//! Summer owns the gRPC and HTTP listeners. Both decode into the same generated
//! messages, authorize with Carbon metadata, and enter the same domain handlers.
use crate::{
    carbon::Carbon,
    error::{Code, Error, Result},
    matchmaking::Matchmaker,
    pb::*,
    replication::watch,
    simulation::{authority, Simulation},
};
use futures_util::{Stream, StreamExt};
use serde::Serialize;
use serde_json::{json, Value};
use sqlx::PgPool;
use std::{pin::Pin, sync::Arc};
use summer_grpc::tonic::{self, Request, Response, Status};
use summer_web::axum::{
    body::{Body, Bytes},
    extract::{Path, State},
    http::{HeaderMap, StatusCode},
    response::{IntoResponse, Response as HttpResponse},
    Json,
};

#[derive(Clone)]
pub enum Role {
    Matchmaking(Matchmaker),
    Simulation(Simulation),
    Replication(PgPool),
}

#[derive(Clone)]
pub struct Api {
    pub role: Role,
    pub carbon: Arc<Carbon>,
}

type Events<T> = Pin<Box<dyn Stream<Item = Result<T>> + Send>>;
type GrpcEvents<T> = Pin<Box<dyn Stream<Item = std::result::Result<T, Status>> + Send>>;

struct Identity<'a> {
    authorization: Option<&'a str>,
    instance: Option<&'a str>,
}

impl From<Error> for Status {
    fn from(e: Error) -> Self {
        use tonic::Code as G;
        Status::new(
            match e.code {
                Code::Aborted => G::Aborted,
                Code::AlreadyExists => G::AlreadyExists,
                Code::InvalidArgument => G::InvalidArgument,
                Code::NotFound => G::NotFound,
                Code::FailedPrecondition => G::FailedPrecondition,
                Code::ResourceExhausted => G::ResourceExhausted,
                Code::OutOfRange => G::OutOfRange,
                Code::Unavailable => G::Unavailable,
                Code::Internal => G::Internal,
                Code::Unauthenticated => G::Unauthenticated,
                Code::PermissionDenied => G::PermissionDenied,
                Code::DeadlineExceeded => G::DeadlineExceeded,
            },
            e.message,
        )
    }
}
impl IntoResponse for Error {
    fn into_response(self) -> HttpResponse {
        let status = match self.code {
            Code::Aborted | Code::AlreadyExists => StatusCode::CONFLICT,
            Code::InvalidArgument | Code::OutOfRange => StatusCode::BAD_REQUEST,
            Code::NotFound => StatusCode::NOT_FOUND,
            Code::FailedPrecondition => StatusCode::PRECONDITION_FAILED,
            Code::ResourceExhausted => StatusCode::TOO_MANY_REQUESTS,
            Code::Unavailable => StatusCode::SERVICE_UNAVAILABLE,
            Code::Internal => StatusCode::INTERNAL_SERVER_ERROR,
            Code::Unauthenticated => StatusCode::UNAUTHORIZED,
            Code::PermissionDenied => StatusCode::FORBIDDEN,
            Code::DeadlineExceeded => StatusCode::GATEWAY_TIMEOUT,
        };
        (status, Json(json!({"error":self}))).into_response()
    }
}
impl<'a> Identity<'a> {
    fn http(headers: &'a HeaderMap) -> Self {
        Self {
            authorization: headers.get("authorization").and_then(|v| v.to_str().ok()),
            instance: headers
                .get("application_instance_uuid")
                .and_then(|v| v.to_str().ok()),
        }
    }
    fn grpc(meta: &'a tonic::metadata::MetadataMap) -> Self {
        Self {
            authorization: meta.get("authorization").and_then(|v| v.to_str().ok()),
            instance: meta
                .get("application_instance_uuid")
                .and_then(|v| v.to_str().ok()),
        }
    }
}

impl Api {
    fn authorize(&self, id: Identity<'_>, capability: &str) -> Result<&str> {
        self.carbon
            .authorize(id.authorization, id.instance, capability)
    }
    fn matcher(&self) -> Result<&Matchmaker> {
        match &self.role {
            Role::Matchmaking(m) => Ok(m),
            _ => Err(wrong_role()),
        }
    }
    async fn apply(
        &self,
        id: Identity<'_>,
        req: ApplyCommandRequest,
    ) -> Result<ApplyCommandResponse> {
        let principal = self.authorize(id, "command")?;
        match &self.role {
            Role::Simulation(s) => s.apply(principal, req).await,
            _ => Err(wrong_role()),
        }
    }
    fn ballpark(
        &self,
        id: Identity<'_>,
        req: WatchBallparkRequest,
    ) -> Result<Events<WatchBallparkResponse>> {
        self.authorize(id, "watch_all")?;
        let Role::Simulation(s) = &self.role else {
            return Err(wrong_role());
        };
        let owner = authority(req.authority.as_ref())?.clone();
        Ok(Box::pin(
            watch(
                s.pool.clone(),
                owner,
                Some(s.worker.clone()),
                None,
                req.after_tick,
            )
            .map(|result| {
                result.map(|c| WatchBallparkResponse {
                    header: Some(c.header),
                    upserts: c.upserts,
                    removals: c.removals,
                })
            }),
        ))
    }
    fn view(&self, id: Identity<'_>, req: WatchViewRequest) -> Result<Events<WatchViewResponse>> {
        self.authorize(id, "watch_view")?;
        let Role::Replication(pool) = &self.role else {
            return Err(wrong_role());
        };
        let owner = authority(req.authority.as_ref())?.clone();
        let ego = req
            .ego
            .filter(|e| e.generation > 0 && e.ball_id != 0 && e.ball_id >= -1073741824)
            .ok_or_else(|| Error::new(Code::InvalidArgument, "valid replicated ego required"))?;
        Ok(Box::pin(
            watch(pool.clone(), owner, None, Some(ego), req.after_tick).map(move |result| {
                result.map(|c| WatchViewResponse {
                    header: Some(c.header),
                    ego: Some(ego),
                    upserts: c.upserts.into_iter().filter_map(|b| b.state).collect(),
                    removals: c.removals,
                })
            }),
        ))
    }
}

fn wrong_role() -> Error {
    Error::new(Code::NotFound, "service is hosted on another endpoint")
}

macro_rules! matchmaking_rpc {
    ($(($method:ident, $req:ty, $res:ty, $permission:literal)),*) => {
        #[tonic::async_trait]
        impl matchmaking_service_server::MatchmakingService for Api {
            $(async fn $method(&self, request: Request<$req>) -> std::result::Result<Response<$res>, Status> {
                self.authorize(Identity::grpc(request.metadata()), $permission)?;
                Ok(Response::new(self.matcher()?.$method(request.into_inner()).await?))
            })*
        }
    };
}
matchmaking_rpc!(
    (
        place_together,
        PlaceTogetherRequest,
        PlaceTogetherResponse,
        "place"
    ),
    (
        resolve_placement,
        ResolvePlacementRequest,
        ResolvePlacementResponse,
        "resolve"
    ),
    (
        relocate_match,
        RelocateMatchRequest,
        RelocateMatchResponse,
        "relocate"
    ),
    (
        retire_match,
        RetireMatchRequest,
        RetireMatchResponse,
        "retire"
    )
);

#[tonic::async_trait]
impl simulation_service_server::SimulationService for Api {
    async fn apply_command(
        &self,
        request: Request<ApplyCommandRequest>,
    ) -> std::result::Result<Response<ApplyCommandResponse>, Status> {
        let (meta, _, msg) = request.into_parts();
        Ok(Response::new(self.apply(Identity::grpc(&meta), msg).await?))
    }
    type WatchBallparkStream = GrpcEvents<WatchBallparkResponse>;
    async fn watch_ballpark(
        &self,
        request: Request<WatchBallparkRequest>,
    ) -> std::result::Result<Response<Self::WatchBallparkStream>, Status> {
        let (meta, _, msg) = request.into_parts();
        Ok(Response::new(Box::pin(
            self.ballpark(Identity::grpc(&meta), msg)?
                .map(|r| r.map_err(Into::into)),
        )))
    }
}

#[tonic::async_trait]
impl replication_service_server::ReplicationService for Api {
    type WatchViewStream = GrpcEvents<WatchViewResponse>;
    async fn watch_view(
        &self,
        request: Request<WatchViewRequest>,
    ) -> std::result::Result<Response<Self::WatchViewStream>, Status> {
        let (meta, _, msg) = request.into_parts();
        Ok(Response::new(Box::pin(
            self.view(Identity::grpc(&meta), msg)?
                .map(|r| r.map_err(Into::into)),
        )))
    }
}

fn json_request<T: serde::de::DeserializeOwned>(v: Value) -> Result<T> {
    serde_json::from_value(v).map_err(|e| Error::new(Code::InvalidArgument, e.to_string()))
}
fn ndjson<T: Serialize + Send + 'static>(events: Events<T>) -> HttpResponse {
    let chunks = events.map(|event| {
        let line = match event {
            Ok(msg) => json!({"message":msg}),
            Err(e) => json!({"error":e}),
        };
        Ok::<_, std::convert::Infallible>(Bytes::from(format!("{line}\n")))
    });
    (
        [("content-type", "application/x-ndjson")],
        Body::from_stream(chunks),
    )
        .into_response()
}

pub async fn http_rpc(
    State(api): State<Api>,
    Path((service, method)): Path<(String, String)>,
    headers: HeaderMap,
    Json(body): Json<Value>,
) -> Result<HttpResponse> {
    let id = Identity::http(&headers);
    macro_rules! unary_match {
        ($cap:literal, $call:ident) => {{
            api.authorize(id, $cap)?;
            Json(api.matcher()?.$call(json_request(body)?).await?).into_response()
        }};
    }
    Ok(match (service.as_str(), method.as_str()) {
        ("carbon.destiny.v1.MatchmakingService", "PlaceTogether") => {
            unary_match!("place", place_together)
        }
        ("carbon.destiny.v1.MatchmakingService", "ResolvePlacement") => {
            unary_match!("resolve", resolve_placement)
        }
        ("carbon.destiny.v1.MatchmakingService", "RelocateMatch") => {
            unary_match!("relocate", relocate_match)
        }
        ("carbon.destiny.v1.MatchmakingService", "RetireMatch") => {
            unary_match!("retire", retire_match)
        }
        ("carbon.destiny.v1.SimulationService", "ApplyCommand") => {
            Json(api.apply(id, json_request(body)?).await?).into_response()
        }
        ("carbon.destiny.v1.SimulationService", "WatchBallpark") => {
            ndjson(api.ballpark(id, json_request(body)?)?)
        }
        ("carbon.destiny.v1.ReplicationService", "WatchView") => {
            ndjson(api.view(id, json_request(body)?)?)
        }
        _ => return Err(wrong_role()),
    })
}
