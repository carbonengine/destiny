# Destiny shadow comparison

The reference runs the monolith's Carbon Blue `destiny.Ballpark` and applies recorded commands through its public methods. The candidate runs Summer's manually clocked shadow role. The role uses an isolated PostgreSQL database for admission, command receipts, the native simulation, and the committed read model. It has no production endpoints or Agones allocation.

The driver uses Python 3.12 and the standard library. Any implementation can act as a reference or candidate using the v1 protocol. Process adapters accept one UTF-8 NDJSON request on standard input and return one NDJSON response on standard output. Reserve standard error for diagnostics. An HTTP candidate accepts the same JSON at `POST /shadow/v1/step` and returns a single `application/json` response. Every replay resets the session before sending commands. Run one replay at a time per shadow service.

## Wire contract v1

Reset with `{"op":"reset","solar_system_id":"42","tick_interval_ms":1000}`. Reset optionally accepts an `affinity_keys` array with the allowed spawn affinities and defaults to `["migration"]`. Each subsequent request is `{"op":"tick","commands":[...]}` with up to 256 commands in `carbon.destiny.v1.ApplyCommandRequest` protobuf JSON. Include an empty command array for a tick that evolved without input. Command array order is application order. The shadow authority uses the reset solar system, the match ID `shadow`, and epoch `"1"`.

A successful step returns the completed tick, ordered command outcomes, complete replication records, and total live ball count including private balls. For example, an empty reset returns the following.

```json
{"tick":"0","outcomes":[],"records":[],"live_ball_count":"0"}
```

An outcome is `{"ball":{"ballId":"9007199254740993","generation":"1"}}` or `{"code":"NOT_FOUND","message":"ball lifetime is absent"}`. Each record uses the `carbon.destiny.v1.BallRecord` protobuf JSON field names. The driver validates canonical base64 for 16-byte command IDs and decimal strings for signed and unsigned 64-bit quantities. Successful outcome identities, gRPC status codes, live count, record presence, mode, bubble ID, global flag, and cloak flag are exact. Diagnostic message wording can vary. Records are keyed by ball ID and generation. Private balls contribute to the live count and command outcomes. Physics records cover the trusted replication set. Missing fields with ordinary protobuf scalar defaults are equivalent to explicit defaults. Optional state presence remains significant.

| Floating-point field | Absolute tolerance | Relative tolerance |
| --- | ---: | ---: |
| Position in metres | 1e-6 | 1e-15 |
| Velocity in metres per second | 1e-6 | 1e-10 |
| Radius in metres | 1e-6 | 1e-7 |
| Quaternion components | 1e-6 | 1e-7 |
| Angular velocity in radians per second | 1e-6 | 1e-7 |

Two coordinates agree when the absolute difference is within the greater of the absolute tolerance and the relative tolerance times the greater magnitude. Opposite signs on all four quaternion components represent the same orientation. The driver rejects non-finite numeric values, duplicate keys, unknown fields, wrong tick numbers, and incomplete or duplicate outcomes or ball records.

### NDJSON files

- A scenario starts with `{"format":"destiny-shadow","version":1,"kind":"scenario","name":"example"}` and contains one request per line starting with reset.
- A capture starts with `{"format":"destiny-shadow","version":1,"kind":"capture","name":"example","reference_revision":"abc","source":"fixture"}`. Live observations use `"source":"live"`.
- Each capture frame is `{"type":"step","sequence":0,"request":{...},"response":{...}}`. Sequence starts at reset and increases by exactly one for every completed tick.
- The final line is `{"type":"seal","steps":4,"sha256":"..."}`. The digest covers all preceding bytes including the header and each newline. Promotion also checks the separately approved SHA-256 of the entire file.
- Valid coverage includes at least three ticks, successful spawn and control, at least two successful outcomes in one tick, and observed movement across consecutive ticks.

## Fixture and differential replay

Start a dedicated `DESTINY_ROLE=shadow` service with its own PostgreSQL database and native runtime. From the repository root, set `REFERENCE` to an argument vector for the real Carbon interpreter. For example, with the relocatable native bundle installed at `/opt/destiny-native` and the candidate on port 8080, run the following.

```bash
mkdir -p build/shadow
REFERENCE='["/opt/destiny-native/bin/destiny-native","--python","shadow/reference.py"]'
CANDIDATE='http://127.0.0.1:8080/shadow/v1/step'
python -m shadow mirror shadow/scenarios/ordered.ndjson build/shadow/local-v1.ndjson \
  --reference-command "$REFERENCE" --reference-revision "$(git rev-parse HEAD)" \
  --candidate-http "$CANDIDATE"
python -m shadow replay build/shadow/local-v1.ndjson --require-source fixture \
  --reference-command "$REFERENCE" --candidate-http "$CANDIDATE" --repeat 3
```

`record` runs the monolith alone. `mirror` compares the candidate as each fixture step is observed and publishes the trace once the whole comparison succeeds. `inspect` validates an existing sealed capture and prints its digest and coverage. `replay` validates the capture first and compares every candidate run. Use `--candidate-command` to substitute a process adapter.

CI independently compares the current reference and candidate against checked-in observations from the pre-migration native monolith. It verifies the current scenario inputs against the sealed requests before replay. [Oracle provenance and update policy](oracle/README.md)

The ordered fixture exercises same-tick controls, exact IDs above the JavaScript safe integer range, retries and command conflicts, motion, cloak/visibility changes, stale lifetimes, and private versus replicated ID allocation. The collision fixture spawns and steers two massive balls in the same tick, then measures their collision response. Reference movement uses the original one-second `Evolve()` path and independently maps the application commands. The candidate commits and reads each step through Summer.

The workflow also runs a second isolated Summer instance with a test adapter that adds ten metres to one coordinate before the worker commits tick two. Replay must reject the coordinate through the normal HTTP and database path and leave the success report absent. The fixture artifact includes the expected diagnostic.

## Observe a running monolith

Enable the observer for one new master park with the default physics configuration and the one-second clock. Install the `shadow` Python package alongside the host. For a clock driven by the original native scheduler, attach after the scheduler's first empty priming tick and before gameplay mutations. The host keeps its existing `Ticker.tick()` pre-tick and `ParkUpdateBatcher.send_batch()` post-tick callbacks.

```python
from shadow.live_ticker import TickerCapture

capture = TickerCapture("live.ndjson", "migration park", monolith_revision, park)
ticker.attach_shadow_observer(capture)
```

The observer sees queued controls in the actual order the ticker invokes them, plus immediate remove and visibility changes through `Actions`. For immediate spawn or removal performed by the gameplay host, call the original native method through the same observational boundary.

```python
ball = ticker.shadow_native_call("AddBall", park.AddBall, *native_args)
```

This call returns the original native result. Sampling, translation, and nonblocking queue submission happen on the ticker thread. A background writer persists the capture. The ticker never waits for the file writer or candidate. Unsupported native calls, observed state changes bypassing the boundary, a missed post-tick hook, and recorder overflow invalidate the trace. If a host callback mutates native state through a path outside the ticker and the supported boundary, call `ticker.shadow_unobserved_mutation(reason)` before that mutation. For example, custom native configuration or collision geometry needs its own migration mapping. The observable state fingerprint supplements the hook and covers publicly exposed movement and lifetime state.

Quiesce ingress after a completed tick and call `capture.seal()` to verify coverage and publish the file. Call `ticker.detach_shadow_observer()` when the park retires or the capture ends. The capture records canonical command and ball identifiers. It starts at the empty park boundary, so an existing populated park requires a separate checkpoint format.

## Promotion gate

The workflow builds both runtimes, runs the monolith ticker integration checks, and mirrors and replays the fixtures through the candidate HTTP endpoint. It also loads the same tested image into a disposable Kind cluster and installs the pinned upstream Agones Helm chart. It applies the shadow overlay, waits for PostgreSQL and Ready GameServers, and runs an in-cluster Carbon client against the matchmaker, simulation and replication roles. CI generates the PostgreSQL and Carbon credentials for that cluster.

For a canary, publish the sealed `live.ndjson` from the monolith as the `destiny-live-capture-v1` artifact of an approved run, record its full SHA-256, and dispatch on the default branch with those values and `promote_canary`. The workflow repeats the capture against the isolated candidate three times. Missing, invalid, partial, low-coverage, or differing captures fail the gate. [Workflow configuration](../.github/workflows/destiny-shadow.yml)

The protected `destiny-canary` job uses `CANARY_KUBECONFIG` to apply the canary overlay after checking the comparison report and the exact tested image. The namespace must already have the `destiny-secrets` Secret and a cluster runtime able to pull the repository's GHCR image. The job publishes the tested image and pins the deployment by registry digest. It checks the Kubernetes rollouts and that a GameServer running that digest reaches `Ready`.
