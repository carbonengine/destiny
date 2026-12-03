# Serving acceptance tests

The runner uses the deployed matchmaker, simulation and replication services. A new random solar system isolates each case. The client follows the addresses in the returned placement and tracks allocated ball references for cleanup. The scheduler credential drains the test's own matches.

Copy `profile.example.json` and supply the credentials for a disposable deployment. Run from a network that can resolve the advertised service and worker addresses. HTTP uses Python's standard library. Binary tests use `grpcio`, Protobuf's Python package and `protoc` with proto3 optional support. The client compiles the public `proto/` schema into an isolated descriptor pool. The legacy consumer uses its own frozen, smaller schema. Set `serving.ca_file` to a PEM CA file for private TLS endpoints.

```sh
python tests/e2e/run.py --profile /path/to/serving.json --category command_input_boundaries
python tests/e2e/run.py --profile /path/to/serving.json --name '*receipt*' --report /tmp/receipts.json
python tests/e2e/run.py --list --category capacity_and_long_running_sessions
```

Gameplay needs placement, resolution and command permissions. The trusted reader needs `watch_all`, the gateway needs `watch_view`, and the scheduler needs relocation and retirement. Extend the identity entries with `application_instance_uuid` wherever the deployment binds an authorization value to a Carbon application identity. Authorization cases additionally use a second gameplay principal, a resolve-only principal, a bound credential and a credential from an isolated shadow deployment. The existing-client cases exercise a test player principal with both command and filtered-view access. The network policy isolation case should run against a disposable environment carrying the intended production policy.

## Public fixtures

With the sample profile, the harness runs a loopback fault proxy on an ephemeral port as needed. Its upstream is the actual advertised endpoint. HTTP fixtures can interrupt a request, drop its response after forwarding, delay a request or committed receipt, stall a watch, drop a connection between frames, or reorder two real NDJSON records. gRPC reply faults forward the original binary message with the caller's metadata. Both retain captured upstream replies for independent receipt comparisons. TLS probes create short-lived test certificates with `openssl` and count connections that reached the proxy before an HTTP request was received. The network namespace containing the Carbon client needs access to the runner's loopback interface for those tests.

The `carbon_client` adapter runs under the installed Blue runtime. Its `connect` operation selects a real build and configures its process identity. `invoke` and `start_call` call the published SDK, and `take_result` returns the pending SDK result. `open_watch`, `read_watch` and `close_watch` operate on live SDK streams. `local_input` evolves a real local Ballpark while the same Blue process can hold a remote call. Adapter errors preserve typed SDK failures. A previous client build can be registered as `channels.carbon_client_previous` with its own executable and the environment variable `DESTINY_E2E_CARBON_VERSION=previous_supported`. A deployment-provided driver can expose its higher-level retry policy through `invoke_with_retry`.

The local population fixture spawns and removes large test populations through public commands. `population_workers` controls its bounded concurrency and defaults to 32. `chunk_population` and `removal_population` default to 32,000 and 100,000. Each large-stream test checks that the target really produced multiple chunks. The one-mebibyte bound is measured on the serialized Protobuf message. Configure timeouts, worker capacity, database storage and retention to suit these populations. Cases requiring a single-tick batch submit requests immediately after an observed real tick and verify actual receipt order and tick. Queue saturation uses multiplexed gRPC requests and independently observes pending command IDs. If the measured burst drains before all pending admissions can be established, the harness reports the timing prerequisite. A deployment fixture can hold command draining across that interval.

An optional `serving.kubernetes` object accepts `namespace`, a kubectl `argv` prefix, `fleet`, and `replication_deployment`. Point it at a disposable namespace used exclusively for this run. It identifies an allocated Agones worker from the advertised pod IP and checks its owning GameServer UID, allocated status and fleet against the current case’s public placement before deleting that GameServer in immediate owner-loss cases. It can also read per-container process resident memory and scale the namespace's replication deployment down and back up for a bounded outage. The fixture restores its previous replica count on teardown.

On a small Fleet, set `kubernetes.ready_workers_before_case` and optionally `ready_timeout_seconds` to let Agones replenish retired workers before each independent scenario starts. This reads the public Kubernetes GameServer statuses. Allocation requests inside the scenario still check the matchmaker's actual response, including capacity errors.

An exclusive Fleet with an Agones Buffer FleetAutoscaler can also run fixed-capacity placement cases. Setting `kubernetes.allow_fleet_settings` to `true` enables temporary autoscaler bounds and Fleet scaling. The fixture waits for exactly the requested number of Ready GameServers, runs the public placement race, and restores the previous buffer policy. Set `kubernetes.autoscaler` if its name differs from the Fleet's. Keep concurrent workload runs in a separate namespace when this option is enabled.

## Deployment instrumentation

Register `channels.serving_fixture` with a command or URL to provide deployment-specific capabilities. Each request carries `op`, the case's `system` and the arguments below. A command receives one JSON object per line and returns `{"result": ...}` or `{"error":{"code":"...","message":"..."}}`. An HTTP driver accepts the same object per POST. Return `UNSUPPORTED_CAPABILITY` when an operation is unavailable on the deployment. The harness performs the placement, command, status, frame, receipt and timing assertions independently.

| Operations | Inputs and observable result |
| --- | --- |
| `configure`, `restore` | Apply an isolated `settings` object and return a lease. Restore takes that lease. Cases request eligible worker capacity, alternate listener ports and IPv6, a legacy advertisement or a real additive binding, orientation defaults, a replacement tick interval, a bounded replication outage, a rolling upgrade, or a restored high-tick checkpoint. |
| `hold_tick`, `await_admission`, `release_tick` | Hold the next command drain for an authority while admission continues. Return a gate. Wait for the specified public command ID to enter the gate, then release the tick. |
| `arm_owner_fault`, `await_fault`, `release_fault` | Arm termination or isolation at `now`, `during_admission`, `during_tick` or `replacement_replay`. May restrict by command ID. A divergent-replay injection supplies a position perturbation and reports the candidate's actual placement. Return a lease for the fixture to wait or release. |
| `hold_contact`, `release_contact` | Select first physical contact between two identified balls as the handoff boundary. Allow the public relocation to complete while the fixture holds the next evolution on the former owner. Return a gate. |
| `populate`, `depopulate` | Set up or remove consecutive positive item IDs with the supplied spawn properties. The harness steers an ego out of a populated bubble to produce same-tick removals alongside changes to visible global balls. It checks every lifetime on the public feeds. |
| `expire_history` | Apply the environment's retention mechanism through `through_tick`. With a declared `history_window_ticks`, the built-in fixture waits on the authoritative stream until that window has passed; the case then requests the old cursor. |
| `open_session`, `logout`, `transfer_ego` | Exercise actual session ownership at the public gateway. Opening returns `id`, `metadata`, and `replication_endpoints` keyed by binding. Logout and transfer return after the revocation or reassignment has taken effect. |
| `issue_credential`, `rotate_credential`, `revoke_credential` | Issue the requested capabilities, returning `id` and `metadata`. Rotation preserves the principal. Revocation returns after propagation. Use short-lived test principals. |
| `sample_memory` | For the workload authorities, return a measured total `resident_bytes` using the deployment's published memory accounting scope. |
| `one_shot_proxy`, `await_request`, `captured_reply`, `release_proxy`, `proxy_counts`, `await_disconnect` | For a deployment with a separate network namespace, return a client-reachable `uri` and `id`, plus `ca_file` for the wrong-identity TLS probe. Observe or release the actual request. Counts include connections, decoded HTTP requests, and forwarded requests. |
| `open_game_client`, `client_submit`, `client_result`, `client_local_input`, `client_local_state` | Forward these operations to a single real client process. Return its async handle, SDK result or native local tick and `position_m`. The built-in fixture uses the configured `carbon_client` channel. |

Use the system or lease to clean up adapter-owned infrastructure when the process exits, including after a failed test. Multiple simultaneous matches and controlled replacement capacity are required for several categories. Session-bound authorization, game-client upgrades, queue limits, and engine fault injection depend on the target deployment's capabilities.

### Example fixture exchanges

The strings below stand in for the actual authority, handles and credentials. Each request and reply occupies one line on the driver connection. The harness independently sends the `ApplyCommand` call to the advertised worker between opening the gate and waiting for admission.

```jsonl
{"op":"hold_tick","system":"1700000001","authority":{"solarSystemId":"1700000001","matchId":"M","epoch":"4"}}
{"result":"gate-7"}
{"op":"await_admission","system":"1700000001","gate":"gate-7","command_id":"AAECAwQFBgcICQoLDA0ODw=="}
{"result":null}
{"op":"release_tick","system":"1700000001","gate":"gate-7"}
{"result":null}
```

For an immediate owner loss, the fixture terminates the owning worker. The harness then independently polls `ResolvePlacement` for a higher epoch and compares the new worker's receipts and observation. A replay divergence injector uses the same authority with `phase="replacement_replay"`, `fault="alter_replay_position"` and `delta_m`. Its `await_fault` reply includes the candidate's actual, probeable `candidate_placement` in the public Placement format.

```jsonl
{"op":"arm_owner_fault","system":"1700000001","authority":{"solarSystemId":"1700000001","matchId":"M","epoch":"4"},"phase":"now","fault":"terminate"}
{"result":"worker-loss-3"}
```

For credential rotation, issue and activate the test credential through the deployment's identity manager before returning its metadata. Return only after a replacement credential can authenticate as the same principal, or after the old credential has become invalid for revocation. The harness retries the original input over the serving API with each credential. The value in `metadata.authorization` is the application's actual Carbon authorization header.

The repository includes a Kubernetes credential provider under `tests/e2e/sessions/credential_fixture.py`. Configure it as the `serving_fixture` command with a private JSON file containing `disposable`, `namespace`, a kubectl `argv` prefix in `kubectl`, and `timeout_seconds`. Give the channel a timeout long enough for the deployment rollouts. The serving cases issue credentials before placing the match. The deployment's treatment of current allocated workers during rotation or revocation is observable in subsequent requests to that match.

```jsonl
{"op":"issue_credential","system":"1700000001","capabilities":["command","watch_all"]}
{"result":{"id":"key-1","metadata":{"authorization":"disposable-token","application_instance_uuid":"test-process"}}}
{"op":"rotate_credential","system":"1700000001","credential":"key-1"}
{"result":{"id":"key-2","metadata":{"authorization":"replacement-token","application_instance_uuid":"test-process"}}}
{"op":"revoke_credential","system":"1700000001","credential":"key-2"}
{"result":null}
```

For a session gateway, `open_session` accepts `authority` and `ego` and returns a session handle, request metadata, and the actual gateway origins under `replication_endpoints.grpc` and `replication_endpoints.http-protojson`. A `transfer_ego` request carries `source`, `destination`, `authority`, and the full `ego` generation. The harness leaves the old watch open across the transfer and probes both sessions directly.

A partial fixture can return `{"error":{"code":"UNSUPPORTED_CAPABILITY","message":"no admission gate on this cluster"}}`. Public socket operations and local population setup then use the built-in fixture. Ordered batches can establish admission using a conflicting command under an unbound affinity, which cannot claim the command ID before the original input. The tests still verify the returned commit ticks and successful indexes. Other error codes retain their original meaning and fail the operation.

## Measured workload objectives

Set `serving.objectives` from the deployment's declared support envelope. Omitted budgets make the associated cases unavailable. The harness measures durations with a monotonic clock and reconciles accepted commands and live ball references using public observations.

| Keys | Units or meaning |
| --- | --- |
| `peak_players`, `peak_matches`, `load_workers`, `ball_limit`, `queue_limit`, `client_concurrency` | Simultaneous players, allocated matches, load-generator threads, supported dense-park size, pending commands per hot match, and normal client concurrent calls |
| `command_latency_ms`, `view_latency_ms`, `tick_lag_ms`, `recovery_ms` | Maximum command and bootstrap latency, allowable delay per tick above its advertised interval, and time to serve a restored snapshot |
| `measurement_ticks`, `connect_cycles`, `churn_cycles`, `sustain_seconds`, `full_session_ticks`, `history_window_ticks` | Measurement and soak lengths, client/encounter cycles and supported history window |
| `max_request_bytes`, `request_reject_ms`, `memory_bytes` | Request size, maximum rejection latency and peak resident memory |
| `client_deadline_ms`, `deadline_slack_ms`, `tick_counter_boundary` | End-to-end retry deadline, measurement tolerance, and a tick boundary to exercise using a genuine restored session |
| `error_fraction` | An object with maximum failure fractions for `placement`, `command`, and `view`; each value is between zero inclusive and one exclusive |
