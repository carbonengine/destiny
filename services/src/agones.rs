use crate::error::{Code, Error, Result};
use reqwest::{Client, Method, RequestBuilder, StatusCode};
use serde::Deserialize;
use serde_json::{json, Value};
use std::collections::BTreeMap;
use std::net::{IpAddr, SocketAddr};
use std::path::PathBuf;
use std::time::{Duration, SystemTime, UNIX_EPOCH};

const SERVICE_ACCOUNT: &str = "/var/run/secrets/kubernetes.io/serviceaccount";
const POLICY: &str = include_str!("../../deploy/allocation/gameserverallocation.yaml");
const ALLOCATION: &str = "destiny.carbon/allocation-id";
const SOLAR_SYSTEM: &str = "destiny.carbon/solar-system";
const ALLOCATED_AT: &str = "destiny.carbon/allocated-at";

#[derive(Clone)]
pub struct Agones {
    client: Client,
    kube_url: String,
    token_path: PathBuf,
    namespace: String,
    policy: Value,
}

#[derive(Clone)]
pub struct AllocatedWorker {
    pub id: String,
    pub uid: String,
    pub target: String,
    pub http_target: String,
}

#[derive(Deserialize)]
pub struct GameServer {
    metadata: Metadata,
    spec: GameServerSpec,
    status: GameServerStatus,
}

#[derive(Deserialize)]
struct GameServerSpec {
    container: Option<String>,
    #[serde(default)]
    ports: Vec<ContainerPort>,
}

#[derive(Deserialize)]
#[serde(rename_all = "camelCase")]
struct ContainerPort {
    name: Option<String>,
    container_port: Option<u16>,
}

#[derive(Deserialize)]
#[serde(rename_all = "camelCase")]
struct Metadata {
    name: String,
    uid: String,
    #[serde(default)]
    labels: BTreeMap<String, String>,
    #[serde(default)]
    annotations: BTreeMap<String, String>,
    #[serde(default)]
    owner_references: Vec<OwnerReference>,
    deletion_timestamp: Option<String>,
}

#[derive(Deserialize)]
struct OwnerReference {
    kind: String,
    uid: String,
}

#[derive(Deserialize)]
struct GameServerStatus {
    state: String,
}

impl GameServer {
    pub fn id(&self) -> &str {
        &self.metadata.name
    }

    pub fn uid(&self) -> &str {
        &self.metadata.uid
    }

    pub fn allocated(&self) -> bool {
        self.status.state == "Allocated" && self.metadata.deletion_timestamp.is_none()
    }

    pub fn solar_system(&self) -> Option<i64> {
        self.metadata.labels.get(SOLAR_SYSTEM)?.parse().ok()
    }

    pub fn allocation_token(&self) -> Option<&str> {
        self.metadata.labels.get(ALLOCATION).map(String::as_str)
    }

    pub fn old_enough_to_clean_up(&self, grace: Duration) -> bool {
        self.metadata
            .annotations
            .get(ALLOCATED_AT)
            .and_then(|value| value.parse::<u64>().ok())
            .is_some_and(|time| unix_seconds().saturating_sub(time) >= grace.as_secs())
    }
}

#[derive(Deserialize)]
struct GameServerList {
    items: Vec<GameServer>,
}

#[derive(Deserialize)]
#[serde(rename_all = "camelCase")]
struct AllocationStatus {
    state: String,
    #[serde(default)]
    game_server_name: String,
}

#[derive(Deserialize)]
struct Allocation {
    status: AllocationStatus,
}

#[derive(Deserialize)]
struct Pod {
    metadata: Metadata,
    spec: PodSpec,
    status: PodStatus,
}

#[derive(Deserialize)]
struct PodSpec {
    containers: Vec<PodContainer>,
}

#[derive(Deserialize)]
struct PodContainer {
    name: String,
    #[serde(default)]
    ports: Vec<ContainerPort>,
}

#[derive(Deserialize)]
struct PodStatus {
    #[serde(rename = "podIP")]
    pod_ip: Option<IpAddr>,
}

impl Agones {
    pub fn from_env() -> Result<Self> {
        let host = std::env::var("KUBERNETES_SERVICE_HOST")
            .map_err(|_| configuration("KUBERNETES_SERVICE_HOST is required"))?;
        let port = std::env::var("KUBERNETES_SERVICE_PORT").unwrap_or_else(|_| "443".into());
        let address = match host.parse::<IpAddr>() {
            Ok(IpAddr::V6(_)) => format!("[{host}]:{port}"),
            _ => format!("{host}:{port}"),
        };
        let root = PathBuf::from(SERVICE_ACCOUNT);
        let namespace = match std::env::var("DESTINY_AGONES_NAMESPACE") {
            Ok(namespace) => namespace,
            Err(_) => std::fs::read_to_string(root.join("namespace"))
                .map_err(|_| configuration("Kubernetes service account namespace is required"))?,
        };
        let ca = std::fs::read(root.join("ca.crt"))
            .map_err(|_| configuration("Kubernetes service account CA is required"))?;
        let ca = reqwest::Certificate::from_pem(&ca)
            .map_err(|_| configuration("Kubernetes service account CA is invalid"))?;
        let client = Client::builder()
            .add_root_certificate(ca)
            .connect_timeout(Duration::from_secs(3))
            .timeout(Duration::from_secs(10))
            .no_proxy()
            .build()
            .map_err(|_| configuration("cannot create Kubernetes API client"))?;
        let policy = std::env::var("DESTINY_AGONES_ALLOCATION_POLICY")
            .ok()
            .map(std::fs::read_to_string)
            .transpose()
            .map_err(|_| configuration("cannot read Agones allocation policy"))?;
        Self::new(
            client,
            format!("https://{address}"),
            root.join("token"),
            namespace.trim().to_owned(),
            policy.as_deref().unwrap_or(POLICY),
        )
    }

    pub fn new(
        client: Client,
        kube_url: String,
        token_path: PathBuf,
        namespace: String,
        policy: &str,
    ) -> Result<Self> {
        let policy: Value = serde_yaml::from_str(policy)
            .map_err(|_| configuration("Agones allocation policy is invalid YAML"))?;
        let selectors = policy["spec"]["selectors"].as_array();
        if !is_resource_name(&namespace)
            || policy["apiVersion"] != "allocation.agones.dev/v1"
            || policy["kind"] != "GameServerAllocation"
            || !selectors.is_some_and(|items| {
                !items.is_empty()
                    && items.iter().all(|selector| {
                        selector["gameServerState"] == "Ready"
                            && selector["matchLabels"]["agones.dev/fleet"]
                                .as_str()
                                .is_some_and(is_resource_name)
                    })
            })
        {
            return Err(configuration(
                "Agones allocation policy must select Ready GameServers from named fleets",
            ));
        }
        Ok(Self {
            client,
            kube_url: kube_url.trim_end_matches('/').to_owned(),
            token_path,
            namespace,
            policy,
        })
    }

    pub async fn allocate(&self, solar_system_id: i64, token: &str) -> Result<AllocatedWorker> {
        // The labels outlive this request. A retry can recover a successful POST
        // whose response was lost, even after a matchmaker restart.
        let selector = format!("{ALLOCATION}={token}");
        let mut existing = self.list(&selector).await?;
        existing.sort_unstable_by(|a, b| a.id().cmp(b.id()));
        if let Some(server) = existing
            .into_iter()
            .find(|server| server.allocated() && server.solar_system() == Some(solar_system_id))
        {
            return self.route(server).await;
        }

        let mut policy = self.policy.clone();
        policy["spec"]["metadata"]["labels"][ALLOCATION] = json!(token);
        policy["spec"]["metadata"]["labels"][SOLAR_SYSTEM] = json!(solar_system_id.to_string());
        policy["spec"]["metadata"]["annotations"][ALLOCATED_AT] = json!(unix_seconds().to_string());
        let path = format!(
            "/apis/allocation.agones.dev/v1/namespaces/{}/gameserverallocations",
            self.namespace
        );
        let allocation: Allocation = self
            .request(Method::POST, &path)
            .await?
            .json(&policy)
            .send()
            .await
            .map_err(api_error)?
            .error_for_status()
            .map_err(api_error)?
            .json()
            .await
            .map_err(api_error)?;
        match allocation.status.state.as_str() {
            "Allocated" => {
                let server = self
                    .game_server(&allocation.status.game_server_name)
                    .await?
                    .filter(|server| {
                        server.allocated()
                            && server.solar_system() == Some(solar_system_id)
                            && server.metadata.labels.get(ALLOCATION).map(String::as_str)
                                == Some(token)
                    })
                    .ok_or_else(|| {
                        Error::new(Code::Unavailable, "allocated GameServer is not available")
                    })?;
                self.route(server).await
            }
            "UnAllocated" => Err(Error::new(
                Code::ResourceExhausted,
                "no Ready Agones GameServer is available",
            )),
            _ => Err(Error::new(
                Code::Unavailable,
                "Agones could not complete GameServer allocation",
            )),
        }
    }

    pub async fn managed_game_servers(&self) -> Result<Vec<GameServer>> {
        self.list(ALLOCATION).await
    }

    async fn list(&self, selector: &str) -> Result<Vec<GameServer>> {
        let list: GameServerList = self
            .request(Method::GET, &self.game_server_path())
            .await?
            .query(&[("labelSelector", selector)])
            .send()
            .await
            .map_err(api_error)?
            .error_for_status()
            .map_err(api_error)?
            .json()
            .await
            .map_err(api_error)?;
        Ok(list.items)
    }

    pub async fn game_server(&self, name: &str) -> Result<Option<GameServer>> {
        let path = self.named_game_server_path(name)?;
        let response = self
            .request(Method::GET, &path)
            .await?
            .send()
            .await
            .map_err(api_error)?;
        if response.status() == StatusCode::NOT_FOUND {
            return Ok(None);
        }
        Ok(Some(
            response
                .error_for_status()
                .map_err(api_error)?
                .json()
                .await
                .map_err(api_error)?,
        ))
    }

    pub async fn delete(&self, name: &str, uid: &str) -> Result<()> {
        let path = self.named_game_server_path(name)?;
        let response = self
            .request(Method::DELETE, &path)
            .await?
            .json(&json!({
                "apiVersion": "v1",
                "kind": "DeleteOptions",
                "preconditions": { "uid": uid }
            }))
            .send()
            .await
            .map_err(api_error)?;
        if !matches!(
            response.status(),
            StatusCode::NOT_FOUND | StatusCode::CONFLICT
        ) {
            response.error_for_status().map_err(api_error)?;
        }
        Ok(())
    }

    async fn route(&self, server: GameServer) -> Result<AllocatedWorker> {
        if !is_resource_name(server.id()) {
            return Err(Error::new(
                Code::Unavailable,
                "invalid Agones GameServer name",
            ));
        }
        // Agones addresses describe the node. Use the owning Pod IP for an
        // internal route without allocating or exposing a node host port.
        let path = format!("/api/v1/namespaces/{}/pods/{}", self.namespace, server.id());
        let pod: Pod = self
            .request(Method::GET, &path)
            .await?
            .send()
            .await
            .map_err(api_error)?
            .error_for_status()
            .map_err(api_error)?
            .json()
            .await
            .map_err(api_error)?;
        worker_route(server, pod)
    }

    fn game_server_path(&self) -> String {
        format!(
            "/apis/agones.dev/v1/namespaces/{}/gameservers",
            self.namespace
        )
    }

    fn named_game_server_path(&self, name: &str) -> Result<String> {
        if !is_resource_name(name) {
            return Err(Error::new(
                Code::Unavailable,
                "invalid Agones GameServer name",
            ));
        }
        Ok(format!("{}/{name}", self.game_server_path()))
    }

    async fn request(&self, method: Method, path: &str) -> Result<RequestBuilder> {
        // Projected service account tokens rotate while a Pod is running.
        let token = tokio::fs::read_to_string(&self.token_path)
            .await
            .map_err(|_| Error::new(Code::Unavailable, "Kubernetes token is unavailable"))?;
        Ok(self
            .client
            .request(method, format!("{}{path}", self.kube_url))
            .bearer_auth(token.trim()))
    }
}

fn worker_route(server: GameServer, pod: Pod) -> Result<AllocatedWorker> {
    let ip = pod
        .status
        .pod_ip
        .filter(|_| pod.metadata.deletion_timestamp.is_none())
        .filter(|_| {
            pod.metadata
                .owner_references
                .iter()
                .any(|owner| owner.kind == "GameServer" && owner.uid == server.uid())
        })
        .ok_or_else(|| Error::new(Code::Unavailable, "GameServer Pod route is unavailable"))?;
    let grpc = named_port(&server.spec.ports, "grpc").ok_or_else(|| {
        Error::new(
            Code::Unavailable,
            "GameServer has no named grpc container port",
        )
    })?;
    let game_container = server
        .spec
        .container
        .as_deref()
        .filter(|name| !name.is_empty())
        .unwrap_or("simulation");
    let http = pod
        .spec
        .containers
        .iter()
        .find(|container| container.name == game_container)
        .and_then(|container| named_port(&container.ports, "http"))
        .ok_or_else(|| Error::new(Code::Unavailable, "simulation Pod has no named http port"))?;
    Ok(AllocatedWorker {
        id: server.metadata.name,
        uid: server.metadata.uid,
        target: format!("http://{}", SocketAddr::new(ip, grpc)),
        http_target: format!("http://{}", SocketAddr::new(ip, http)),
    })
}

fn named_port(ports: &[ContainerPort], name: &str) -> Option<u16> {
    ports
        .iter()
        .find(|port| port.name.as_deref() == Some(name))
        .and_then(|port| port.container_port)
        .filter(|port| *port > 0)
}

#[derive(Clone)]
pub struct Sdk {
    client: Client,
    url: String,
}

pub struct SdkGameServer {
    pub name: String,
    pub state: String,
}

#[derive(Deserialize)]
struct SdkGameServerResponse {
    #[serde(rename = "object_meta", alias = "objectMeta")]
    metadata: SdkMetadata,
    status: GameServerStatus,
}

#[derive(Deserialize)]
struct SdkMetadata {
    name: String,
}

impl Sdk {
    pub fn from_env() -> Result<Self> {
        let port = std::env::var("AGONES_SDK_HTTP_PORT").unwrap_or_else(|_| "9358".into());
        let port = port
            .parse::<u16>()
            .ok()
            .filter(|port| *port > 0)
            .ok_or_else(|| configuration("AGONES_SDK_HTTP_PORT is invalid"))?;
        let client = Client::builder()
            .timeout(Duration::from_secs(3))
            .no_proxy()
            .build()
            .map_err(|_| configuration("cannot create Agones SDK client"))?;
        Ok(Self {
            client,
            url: format!("http://127.0.0.1:{port}"),
        })
    }

    pub async fn get_game_server(&self) -> Result<SdkGameServer> {
        let server: SdkGameServerResponse = self
            .client
            .get(format!("{}/gameserver", self.url))
            .send()
            .await
            .map_err(sdk_error)?
            .error_for_status()
            .map_err(sdk_error)?
            .json()
            .await
            .map_err(sdk_error)?;
        Ok(SdkGameServer {
            name: server.metadata.name,
            state: server.status.state,
        })
    }

    pub async fn ready(&self) -> Result<()> {
        self.post("ready").await
    }

    pub async fn health(&self) -> Result<()> {
        self.post("health").await
    }

    pub async fn shutdown(&self) -> Result<()> {
        self.post("shutdown").await
    }

    async fn post(&self, action: &str) -> Result<()> {
        self.client
            .post(format!("{}/{action}", self.url))
            .json(&json!({}))
            .send()
            .await
            .map_err(sdk_error)?
            .error_for_status()
            .map_err(sdk_error)?;
        Ok(())
    }
}

fn unix_seconds() -> u64 {
    SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .unwrap_or_default()
        .as_secs()
}

fn is_resource_name(value: &str) -> bool {
    !value.is_empty()
        && value.len() <= 253
        && value
            .bytes()
            .all(|byte| matches!(byte, b'a'..=b'z' | b'0'..=b'9' | b'-' | b'.'))
}

fn configuration(message: &str) -> Error {
    Error::new(Code::Internal, message)
}

fn api_error(error: reqwest::Error) -> Error {
    Error::new(
        Code::Unavailable,
        format!("Kubernetes Agones API request failed ({error})"),
    )
}

fn sdk_error(error: reqwest::Error) -> Error {
    Error::new(
        Code::Unavailable,
        format!("Agones SDK request failed ({error})"),
    )
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn publishes_the_worker_ports_from_the_game_server_and_pod() {
        let server = serde_json::from_value(json!({
            "metadata": {"name": "worker", "uid": "gs-uid"},
            "spec": {
                "container": "game",
                "ports": [{"name": "grpc", "containerPort": 51051, "hostPort": 7210}]
            },
            "status": {"state": "Allocated"}
        }))
        .unwrap();
        let pod = serde_json::from_value(json!({
            "metadata": {
                "name": "worker",
                "uid": "pod-uid",
                "ownerReferences": [{"kind": "GameServer", "uid": "gs-uid"}]
            },
            "spec": {
                "containers": [
                    {"name": "sidecar", "ports": [{"name": "http", "containerPort": 8080}]},
                    {"name": "game", "ports": [{"name": "http", "containerPort": 8181}]}
                ]
            },
            "status": {"podIP": "fd00::7"}
        }))
        .unwrap();
        let worker = worker_route(server, pod).unwrap();
        assert_eq!(worker.target, "http://[fd00::7]:51051");
        assert_eq!(worker.http_target, "http://[fd00::7]:8181");
    }
}
