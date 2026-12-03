# Original and distributed architecture

## One tick in the original monolith

A Blue process hosts a native `destiny.Ballpark`. A server ticker coordinates actions, bubble membership and the update batcher around the park clock. `Ballpark` calls `DoPreTick`, advances its native simulation through `Evolve`, then calls `DoPostTick`. Movement, collisions and relative positions of balls in that park share one simulation state. The Blue method table is the boundary used by the game host. {{original src/Ballpark.cpp}} · {{original src/Ballpark_Blue.cpp}} · {{original python/destiny/net/server/_baseticker.py}}

The server ticker processes timestamped actions and bubble changes. The batcher prepares updates for the corresponding clients. A client installs binary park state, keeps simulation history and can resynchronize its local park to a server stamp. A full initial state, a later update and a client-side prediction have different roles when reviewing delivery regressions. {{original python/destiny/net/server/_ticker.py}} · {{original python/destiny/net/server/_parkupdatebatcher.py}} · {{original python/destiny/net/client/_ticker.py}}

## One tick in the distributed service

| Step | Authority and observable result | Reviewed source |
| --- | --- | --- |
| 1. Place an interacting group | The caller submits a solar system and the affinity keys for all participants before enabling an interaction. Matchmaking binds overlapping keys to one match. A request spanning two live matches fails, so the caller can keep the interaction inactive. | {{current proto/carbon/destiny/v1/matchmaking.proto}} · {{current services/src/matchmaking.rs}} |
| 2. Acquire a worker | For a new match, the matchmaker submits the YAML allocation policy to Agones. It selects a Ready GameServer in the environment’s Fleet. The returned placement names the authority, epoch and supported endpoint origins. | {{current deploy/allocation/gameserverallocation.yaml}} · {{current deploy/base/simulation.yaml}} · {{current services/src/agones.rs}} |
| 3. Admit a command | The caller addresses that authority and supplies a command ID. The worker orders the command and runs the complete native park. Each ball reference includes its generation, so reusing an item ID cannot redirect an older command to its successor. | {{current proto/carbon/destiny/v1/simulation.proto}} · {{current proto/carbon/destiny/v1/ballpark.proto}} · {{current services/src/engine.rs}} |
| 4. Commit a tick | PostgreSQL holds the affinity bindings, ownership and journal. The writer fences the commit against its epoch and records the ordered input, command outcomes and observations. A replacement owner replays committed input and verifies the recovered frames before serving. | {{current services/src/simulation.rs}} · {{current services/src/matchmaking.rs}} · {{current deploy/base/postgres.yaml}} |
| 5. Deliver a view | Replication reads committed state and emits snapshots or deltas for the observer’s ball lifetime. The session gateway authenticates the player and binds the player to the authorized ego. The client resumes from its last completely installed tick. | {{current proto/carbon/destiny/v1/replication.proto}} · {{current services/src/replication.rs}} |

A fleet and an escort in open space share the `public` affinity in their solar system. They can collide or change each other’s motion in one tick, so their simulation belongs on one worker even while they occupy different visibility bubbles. An encounter with an independent causal boundary can be placed on another worker. A whole match can relocate. Joining two already-live matches requires a safe gameplay boundary and fresh placement. {{current proto/README.md}}

## Hosting, Carbon compatibility and allocation

| Component | Owned responsibility and review boundary |
| --- | --- |
| Summer (summer-rs) | Hosts the gRPC and HTTP listeners and binds the same domain operations. The HTTP binding uses ProtoJSON and streams newline-delimited frames. Placement advertises which bindings a caller can select. Transport changes belong here and in the binding clients. {{current services/src/main.rs}} · {{current services/src/transport.rs}} |
| carbon-grpc and Blue | The native `destiny_carbon` client uses Carbon’s process UUID and authorization token. It exposes the service APIs to Blue callers. The compatibility boundary covers caller identity, field encoding, error codes and streamed replies. {{current services/carbon/bridge.cpp}} · {{current services/carbon/__init__.py}} |
| Agones and Kubernetes | Fleet, FleetAutoscaler, allocation selectors, requests, limits and overlays are reviewable YAML. Matchmaking interprets the game’s affinity keys and asks Agones to allocate the selected capacity. The simulation role drives its Agones SDK lifecycle. {{current deploy/base/simulation.yaml}} · {{current deploy/base/matchmaking.yaml}} · {{current deploy/README.md}} |

## Shadow traffic during migration

The original process can observe the native call order and seal a tick capture. The candidate runs a separate, manually clocked session. A peer can implement the versioned reset/tick/response contract over NDJSON pipes or HTTP regardless of its host language. The comparator checks command outcomes, ball lifetimes, visibility and completed physics state with documented field tolerances. An unmapped mutation invalidates a live capture. The workflow exercises a deliberately incorrect candidate and checks an independently approved capture before canary promotion. {{current shadow/README.md}} · {{current shadow/live_ticker.py}} · {{current shadow/contract.py}} · {{current .github/workflows/destiny-shadow.yml}}

The supplied database manifest runs one PostgreSQL replica. Journal retention and replay time increase with match length. The service’s recovery behavior and a deployment’s storage availability are separate checks in the [test suites](tests.md). {{current services/README.md}}
