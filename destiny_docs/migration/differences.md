# Behavior and source changes

The historical side comes from Git commit `{{revision}}`. The current side uses the exact checkout read by this build, including local edits. Each text diff uses those two inputs. The downloadable inventory also records file modes and SHA-256 digests, including for shipped executables. Its `scope` field identifies the first-party runtime, contract, deployment, test and build paths compared. The [test index](tests.md) links individual behaviors to the code that checks them.

## What to verify

| Behavior | Original monolith | Distributed migration | Check to run or inspect |
| --- | --- | --- | --- |
| Advance time | The park clock drives the native pre-tick, evolution and post-tick cycle. | New Blue methods configure a fresh paused park and take exactly one native step. The worker controls when an ordered batch becomes a committed tick. | Inspect {{current src/Thunkers.cpp}} and the original {{original src/Ballpark.cpp}}. Run `fixed_ticks_and_client_interpolation` and `park_clock_and_lifetimes`. |
| Keep interacting objects local | A Ballpark already contains the balls used in collision, movement and pursuit calculations. | `PlaceTogether` makes co-location a public admission contract. Overlap, capacity exhaustion and conflicting live bindings have observable outcomes. | Compare {{current proto/carbon/destiny/v1/matchmaking.proto}} and {{current deploy/allocation/gameserverallocation.yaml}}. Run `affinity_matchmaking` and `collision_response`. |
| Identify an action and retry | Blue calls mutate the current park, with action history used for delivery. | The API adds a caller-scoped command ID, ball generations and an authority epoch. A lost reply can be retried after ownership recovery. | Inspect {{current proto/carbon/destiny/v1/simulation.proto}}. Run `command_receipts_and_ordering`, `distributed_entity_lifetimes` and `ownership_recovery_and_retirement`. |
| Deliver state | The native binary stream and Blue client maintain client park state and prediction history. | The legacy client remains a compatibility surface. New observers receive committed, ego-scoped frames and resume from a complete tick. | Compare {{original python/destiny/net/client/_ticker.py}} and {{current proto/carbon/destiny/v1/replication.proto}}. Run `legacy_ball_stream_compatibility`, `legacy_update_delivery` and `tick_streams_and_resumption`. |
| Route a remote call | The host can call the Blue interface in-process. | Carbon identity and Blue client methods span the network. Summer serves gRPC and HTTP bindings for the same operations. | Compare {{current services/carbon/bridge.cpp}} and {{current services/src/transport.rs}}. Run `public_bindings_and_compatibility` and `authorization_and_session_isolation`. |
| Capture a reference | The original server processes actions and dispatches its post-tick updates. | Observation hooks in the monolith adapter can record which native mutations finished. Sealed captures compare with an isolated candidate at the public step boundary. | Review the three Python server diffs below and {{current shadow/observer.py}}. Run `live_monolith_capture`, `shadow_gameplay_comparison` and `shadow_interchange_and_integrity`. |
| Ship a change | The historical C++ build and tests cover native primitives and Blue behavior. | Optimized Rust entry points coordinate contract checks, native packaging, replay, cluster probes, docs and release evidence. Kubernetes applies the canary only after the workflow’s approval and comparison checks. | Review {{current .github/workflows/destiny-shadow.yml}} and {{current .github/workflows/destiny-docs.yml}}. Run `release_evidence_and_promotion` and `allocation_resources_and_rollouts`. |

## Reproduce the checks

Run these commands from the repository root. The installer verifies that the shipped executables can be rebuilt from the pinned Rust source and toolchain. The contract stage checks the schema and test harness. The docs stage rebuilds the historical inventory and the current review bundle and verifies its local links and evidence.

```sh
pwsh -NoProfile -File tools/Install-RustWorkflows.ps1 -VerifyOnly
ci=.github/workflows/target/x86_64-unknown-linux-musl/release
"$ci/ci-shadow" contract
"$ci/ci-docs"
```

Run the catalog audit to check implementation coverage. Supply the deployment’s public test profile to exercise the behaviors below. The profile supplies targets, identities and a disposable fault environment. Each report identifies passes, observed failures and unavailable capabilities. A complete report can contain failures.

```sh
python3 tests/e2e/run.py --audit
python3 tests/e2e/run.py --category affinity_matchmaking --profile "$DESTINY_E2E_PROFILE" --report affinity.json
python3 tests/e2e/run.py --profile "$DESTINY_E2E_PROFILE" --report acceptance.json
```

To compare the native monolith with the distributed candidate and exercise the real Kubernetes path, run `ci-shadow differential` on the Linux CI host with the native image build, Docker, kind, Helm and kubectl available. The stage also requires a known faulty candidate to produce a failing comparison. Inspect the uploaded mismatch and cluster reports alongside any successful comparison. The [test inventory](tests.md) includes the original C++ and Python test declarations and the cross-language roadmap checks.
