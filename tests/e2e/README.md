# Destiny end-to-end acceptance suite

The runner executes the names in `roadmaps/test_suite`. The clients place groups, submit commands, consume complete public frames, exchange released client packets and replay captured games. The test process owns the expected results. A replacement game server can be written in any language.

```sh
python3 tests/e2e/run.py --audit
python3 tests/e2e/run.py --category shadow_gameplay_comparison
python3 tests/e2e/run.py --list --name '*handoff*'
python3 tests/e2e/run.py --profile /path/to/disposable-lab.json --report acceptance.json
```

Use Python 3.11 or later. Each `--category` is a roadmap filename stem. Repeat `--name` for alternative glob patterns. A run succeeds when every selected case passes. The report distinguishes failed assertions and transport errors, unavailable instruments, and missing implementations. The audit checks registration only. Binary gRPC clients also need `protoc`, `protobuf` and `grpcio` in the test environment.

## Connecting a target

| Surface | Setup |
| --- | --- |
| Placement, simulation, replication, game clients and transport faults | Supply the public matchmaker origins and issued test principals. Worker and observer addresses come from placement replies and must be reachable by the runner. [Serving setup](serving/README.md) |
| Flight, contact, targeting, scans and game notifications | Connect a controllable game or the packaged Carbon adapter. The curve observer reads the rendering interface used for visual interpolation. [Gameplay protocol](gameplay/README.md) |
| Released binary streams, client prediction and update delivery | Use separate candidate and released client channels. A frozen byte fixture exercises a candidate reader directly. [Legacy protocol and fixture](legacy/README.md) |
| Migration, capture, diagnosis and promotion | Use the public replay CLI, an isolated step endpoint, the original game host and disposable release controls. [Migration setup](migration/README.md) |
| Deployments, isolation, outage injection, backups and rollouts | Supply the disposable environments and their public operator controls. [Operator setup](operations/README.md) |

Pass multiple profiles to combine those surfaces. Later settings override earlier ones and arrays are replaced as a unit. The same profile can exercise an alternative deployment by replacing the endpoint origins and test adapters. Identities and deployment objectives, including latency and recovery targets, come from the deployment under test.

```sh
python3 tests/e2e/run.py \
  --profile tests/e2e/gameplay/profile.json \
  --profile tests/e2e/legacy/profile.json \
  --profile tests/e2e/operations/profile.json \
  --profile /path/to/disposable-lab.json \
  --report acceptance.json
```

Each process channel is an argv array such as `["./my-game-driver", "--stdio"]`. The runner sends one UTF-8 JSON object per line. A successful response contains `{"result":value}`. A rejected operation contains `{"error":{"code":"NOT_FOUND","message":"..."}}`. An instrument can report `UNSUPPORTED_CAPABILITY` when the selected lab cannot perform a requested operation. The runner records that case as unavailable and exits unsuccessfully. Keep diagnostics on stderr. A channel can also provide a `url` accepting JSON POST with the same envelopes. `{repo}`, `{suite}` and `{tmp}` in argv, environment values and the working directory refer to the checkout, suite directory and current case's temporary directory.

Every case gets fresh channels. A channel may retain named sessions across requests in that case. The runner bounds requests with `timeoutSeconds` and waits for clean process exit for `shutdownSeconds`. Isolate deployment controls, backups and resettable clocks from other runs. Suite cases can terminate workers, change capacity, interrupt storage and replace the contents of the configured restore sandbox.

The cross-session scenarios use `shadow_candidate_http` for a dedicated manually clocked instance. For the locale trial supply `session_locale_endpoints` as a mapping from two supported locale names to step endpoints actually launched under those locales. The rotated-credential trial uses a separate `environments.canary` serving profile.

The CI workflow runs the roadmap audit, driver regression checks, the comparator, selected real Agones client sessions, the Carbon delivery suite and migration replay checks. Reports list the cases each job exercised. A complete deployment acceptance run uses the last command above with the deployment's own fixture profile.
