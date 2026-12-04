# Distributed Destiny server

A match owns one complete native Ballpark. Matchmaking binds all affinities that could interact before it admits their balls. The simulation GameServer orders commands, resolves movement and collisions locally, and commits the tick. Replication publishes the result to session gateways. Independent matches can run on different workers. [Placement and wire contract](../proto/README.md)

| Process | Responsibility |
| --- | --- |
| `matchmaker` | Bind affinities in PostgreSQL, submit the YAML allocation policy to Agones, return service endpoints, and reconcile failed or retired workers. |
| `simulation` | Own one match per allocated GameServer. Run the existing Carbon engine through Blue and commit commands, receipts and observations under one ownership epoch. |
| `replication` | Read committed ticks and publish snapshots and deltas for an authorized observer's current ball generation. |
| `shadow` | Replay inputs against an isolated, manually clocked instance of the production simulation and receipt path. |

Agones Fleet, FleetAutoscaler and GameServerAllocation YAML select Ready capacity and control its size. The matchmaker serializes overlapping affinity requests in each solar system. If the proposed keys already belong to two independent matches, admission fails. A load change cannot split an active Ballpark. [Allocation policy](../deploy/allocation/gameserverallocation.yaml) · [Cluster setup](../deploy/README.md)

## Summer and Carbon

Summer runs the listeners. Its gRPC plugin serves the generated Protobuf API. Its web plugin serves the same seven methods as HTTP ProtoJSON, including streaming responses as newline-delimited JSON. Both bindings enter the same authentication and domain handlers. A new transport can map requests and streaming results at this boundary. Each placement advertises the URI for each supported binding. [Summer bindings](src/transport.rs) · [Placement schema](../proto/carbon/destiny/v1/matchmaking.proto)

The `destiny_carbon` Blue module builds the upstream carbon-grpc identity implementation and the generated Destiny gRPC clients. It applies Carbon's process UUID and authorization token to native calls. Its HTTP adapter obtains the same identity from carbon-grpc. The cluster uses private service endpoints and service credentials. Session gateways with `watch_view` must authenticate the player and bind that session to its authorized ego before subscribing. [Carbon client source](carbon/) · [Upstream carbon-grpc](https://github.com/QuasarRay/carbon-grpc)

The following works in a standalone Blue script. A managed gameplay tasklet can call `place()` directly. Supply credentials for a gameplay principal from the deployment's secret store.

```python
import os
from destiny_carbon import Client, GrpcTransport, HttpTransport, configure_identity, run_standalone

def place():
    configure_identity(os.environ["CARBON_INSTANCE_UUID"], os.environ["CARBON_AUTHORIZATION"])
    matcher = Client(GrpcTransport("destiny-matchmaker:50051"))
    placement = matcher.call("PlaceTogether", {
        "solarSystemId": "30000142", "affinityKeys": ["public", "fleet-42"],
    })["placement"]
    origins = {entry["binding"]: entry["uri"] for entry in placement["simulationEndpoints"]}
    return placement["authority"], Client(HttpTransport(origins["http-protojson"]))

authority, simulation = run_standalone(place)
```

Calls use Protobuf JSON field names, base64 command IDs, and decimal strings for 64-bit identifiers. Native gRPC calls yield the Blue gameplay tasklet while an OS thread waits for I/O. Use a stream as a context-managed generator, for example `with contextlib.closing(client.watch("WatchView", request)) as frames:`. Resume from the last fully installed tick after reconnecting. [Client integration test](tests/cluster_smoke.py)

## Build and configure

Build from the repository root with Docker BuildKit on Linux x86-64. The runtime image includes the Summer server, native engine and Carbon client. The CMake client build downloads a checksum-pinned upstream carbon-grpc archive. To use an existing checkout when building the client separately, pass `-DFETCHCONTENT_SOURCE_DIR_CARBON_GRPC=/path/to/carbon-grpc`. [Native build](native/README.md)

```sh
docker build --platform linux/amd64 -t destiny-native:local -f services/native/Dockerfile .
docker build --platform linux/amd64 -t destiny-services:local -f services/Dockerfile .
cargo build --locked --manifest-path services/Cargo.toml
```

The Cargo build requires `protoc` on PATH. The Agones overlays supply role configuration for Kubernetes. For a manually clocked local replay, use a dedicated PostgreSQL database and a packaged native runtime.

```sh
DESTINY_ROLE=shadow DATABASE_URL="$SHADOW_DATABASE_URL" \
  DESTINY_NATIVE_BIN=/opt/destiny-native/bin/destiny-native \
  services/target/debug/destiny-server
```

| Setting | Meaning |
| --- | --- |
| `DESTINY_ROLE`, `DATABASE_URL` | Select the process and its PostgreSQL database. The shadow account must be able to create and drop private schemas. |
| `DESTINY_CREDENTIALS_FILE` | JSON array of principals, authorization values, optional application UUIDs, and capabilities. Required for the three serving roles. |
| `DESTINY_NATIVE_BIN`, `DESTINY_TICK_INTERVAL_MS` | Native executable and new match tick duration. Defaults are the packaged engine and 1,000 ms. Recovery uses the recorded interval. |
| `DESTINY_BIND`, `DESTINY_HTTP_PORT`, `DESTINY_GRPC_PORT` | Listener overrides. The worker serves HTTP on 8081 and gRPC on 50051. Other serving roles use 8080 and 50051. The manual shadow listens on loopback HTTP by default. |
| `DESTINY_AGONES_ALLOCATION_POLICY` | Optional path to the namespaced GameServerAllocation YAML. The matchmaker uses the Kubernetes service account for allocation. |
| `DESTINY_REPLICATION_TARGET`, `DESTINY_REPLICATION_HTTP_TARGET` | Advertised gRPC target and optional HTTP origin for replication. |

To change the worker ports, update its listener environment, the Agones port named `grpc`, and the game container port named `http` in the Fleet. The matchmaker reads those declarations for each allocation and records the two endpoints together. The replication Service can expose its own HTTP origin.

## Recovery and migration

The worker holds the fenced match row through each native tick and PostgreSQL commit. Lost RPC replies can be retried under the same caller and command ID. A new owner replays ordered inputs against a fresh native process, verifies every recorded frame, then accepts traffic under the new epoch. Recovery time and retained journal size grow with match length. The bundled database uses a single PostgreSQL replica and a persistent volume. [Journal and recovery](src/simulation.rs) · [Database configuration](../deploy/base/postgres.yaml)

CI compares the candidate against independently recorded monolith observations, checks that a deliberate physics error fails, and runs an in-cluster Blue client through both Summer bindings. A live monolith capture and its approved digest gate promotion of the tested image to canary. Live capture v1 begins with an empty default-configured park and covers the represented command types. An unmapped mutation invalidates the capture. [Capture and replay](../shadow/README.md) · [Canary workflow](../.github/workflows/destiny-shadow.yml)

## CachyOS images and host Kubernetes

Project-owned native and microservice images use the official headless CachyOS base, with build tools isolated in build stages. The runtime has no desktop environment, X11, Tk or display manager. Third-party PostgreSQL and Agones images are unchanged. GitHub's Ubuntu runners remain orchestration hosts; CI uses disposable Kind nodes, while **local development uses host-native K3s**.

From the repository root on CachyOS, run:

~~~powershell
pwsh -NoProfile -File tools/Install-HostK3s.ps1 -Install
$env:KUBECONFIG = Join-Path $HOME '.kube/destiny-k3s.yaml'
kubectl get nodes -o wide
~~~

Use the script without `-Install` to verify an existing installation, and `-RefreshKubeconfig` if credentials rotate. It rejects containerized hosts, keeps a dedicated private kubeconfig instead of overwriting your default, and does not deploy secrets or Agones automatically. Kubernetes Pods still use containers through host-managed K3s/containerd. See [Agones cluster setup](../deploy/README.md).
