# Migration and release acceptance tests

Run the shadow comparison and interchange cases from the repository root.

~~~sh
python tests/e2e/run.py --category shadow_gameplay_comparison --category shadow_interchange_and_integrity
~~~

The test runner invokes the public v1 CLI through an argument vector. The default is the current Python interpreter followed by `-m shadow`. Set `shadow_cli` to test another executable. The two original observations in `shadow/oracle/v1` have independent whole-file SHA-256 pins in the suite. Process and HTTP peers record delivered requests. Some tests use scripted responses so a defect can be introduced on one precise tick. A separate constant-velocity peer calculates its own state from commands. The replacement and framing cases exercise the public step contract with both types of peers.

Set `shadow_candidate_http` to a private, reusable v1 step endpoint for the candidate reset and diagnostics tests. Reset also supports `shadow_candidate_command`, an argv for a process that keeps reading across resets.

## Live monolith

Point `live_capture` at a packaged Carbon interpreter containing the monolith's public Python gameplay package. The sample below uses the repository checkout for the observer and the package's public Ballpark, Actions, Ticker and ParkUpdateBatcher APIs for the game. It runs one process per case. Configure the runtime's library paths as required by its distribution.

~~~json
{
  "channels": {
    "live_capture": {
      "argv": ["/opt/destiny-native/bin/destiny-native", "--python", "{suite}/migration/live_host.py", "{tmp}"]
    },
    "capture_lab": {
      "argv": ["python3", "{suite}/migration/capture_lab.py", "{tmp}"]
    }
  }
}
~~~

The profile can set `live_writer_buffer_ticks` to the actual recorder capacity. It defaults to 64. Supply `live_tick_deadline_ms` from the target's published latency objective. Each latency sample covers the authoritative pre-tick, evolution and post-tick on the host's monotonic clock.

The wire operations below also support an independently written host. Each request carries `op`. Park operations carry `park`, a test-owned name. Replies use the runner's standard result or error envelope.

| Operations | Controls and raw observations |
| --- | --- |
| `open`, `snapshot`, `tick` | Create an empty master park for decimal `system`, read public state, or evolve one second. Return the native `tick` and a `balls` map keyed by decimal ID. Each ball contains position, velocity, mode, radius, mass, cloak/global flags and its optional bubble ID. A timed tick also contains `elapsed_ns`. |
| `command`, `physics` | Invoke the gameplay `method` with the supplied `args`. Return its actual return value or native exception. Encode a returned ball as its decimal ID. `raw_position` calls the park's native position setter outside the observer. `physics` applies and reads back the public orbit setting. |
| `pre`, `evolve`, `post` | Invoke one scheduler phase. This lets the client detach after pre-tick or deliberately omit post-tick. |
| `attach`, `detach`, `seal`, `begin_seal` | Attach capture to `output` with `revision`, detach, seal synchronously, or start sealing on another thread. A refused capture returns `CAPTURE_REJECTED`. |
| `artifact` | Fetch the published bytes as base64 or return JSON null for an absent artifact. The tests validate the bytewise seal independently and run the public inspector. |

The bundled Linux writer instrument compiles a FUSE3 filesystem in the case's temporary directory. It requires a C compiler, pkg-config, libfuse3 development headers and permission to mount a userspace filesystem. A machine with a prebuilt copy of `capture_volume.c` can set `DESTINY_E2E_VOLUME_BIN` to its path. The instrument exposes `mount`, `arm`, `events` and `release`. A rule matches a capture's own directory and one filesystem operation. The tests hold a create or fsync call, or return EIO or ENOSPC from a write. The instrument records each actual matching call. The interruption case terminates the native host at its fsync barrier and reads the surviving backing file. Other operating systems can implement the same channel using their filesystem fault instrumentation.

For candidate disconnect, configure `DESTINY_E2E_CANDIDATE_ARGV` as a JSON argv to start a disposable shadow service and `DESTINY_E2E_CANDIDATE_HEALTH_URL` as its readiness URL. The instrument starts, stops and probes that process while both live parks continue to play.

## Serving diagnostics

The cases use the common serving client for actual placement, submission, receipts and observer streams. Provision the normal serving identities and the additional `gameplay_b`, `denied` and `shadow` identities. Use an isolated, quiet test tenant for production counters. The diagnostics profile accepts `private_path`, `capture_path`, `download_url`, `download_sha256`, `shadow_cpu_quota` in CPU cores, `command_deadline_seconds` and `signal_timeout_seconds` where each case needs them.

The `diagnostics` channel can run `python3 {suite}/migration/diagnostics_host.py /path/to/diagnostics-lab.json`. It reads exported JSON from a local file or HTTP GET endpoint. The adapter settings are the following.

| Setting | Published observation |
| --- | --- |
| `events_ndjson` | An append-only journal shared by the operations and activity exports. Each row has an increasing numeric `sequence` and a `stream`. Correlated command rows include `request_id`, `match_id` and `code`. The client supplies a cursor and waits for a known real command before inspecting a finite window. |
| `usage_json` | JSON with `applied_commands`. The location may interpolate `{scope}`. |
| `signals_json` | JSON with the Boolean `match_unavailable` and `observer_unavailable` signals. The location may interpolate `{match}` and `{epoch}`. |
| `shadow_test_url`, `shadow_cgroup`, `live_reservation_json` | A disposable shadow v1 endpoint, its actual cgroup v2 directory, and the published live CPU reservation containing `cpu_cores`. The helper exercises that endpoint for a bounded time and reads quota, CPU usage and throttled periods. |
| `control_url` | An optional environment controller for controls supplied by the deployment. Set `control_token_env` to the name of an environment variable when it requires bearer authentication. |

The controller accepts `set_control` and returns a lease restored by `restore`. Targets include consumer slot quotas, a principal's token bucket, tick-owner and observer connectivity and the diagnostics sink's ENOSPC fault. `shadow_route` returns the status and endpoint list seen from the actual candidate network identity. `sink_events` returns observed exporter write errors for the lease. A different telemetry backend can provide the full `diagnostics` channel or override selected operations with `controller_operations`.

## Release workflow

Use a disposable release repository, registry and Kubernetes namespace for promotion tests. The release channel can run `python3 {suite}/migration/release_host.py /path/to/release-lab.json {tmp}`. Its configuration identifies `github_repository`, `kube_context`, `namespace`, `disposable` set to true and the optional `image_repository` and `workflow`. Use a control-channel timeout long enough for the workflow to finish. The bridge uses the installed authenticated GitHub CLI, kubectl and skopeo. Direct dispatch requires a GitHub CLI and server that return the new workflow run URL.

The `fixtures` object records setup data from the disposable environment. It contains candidate `revision`, `reference_revision`, independently approved `approved_run` and `approved_capture_sha256`, a passing `fixture_run` and a different `unapproved_run` with a sealed live artifact. Negative scenarios use `drift_and_oracle_revision`, `changed_scenario_revision`, `rebuild_revision`, `contributor_revision`, `private_drift_revision`, `rebuild_archive` and `alternate_manifest`. Prepare the source revisions so the ordinary gate can reach each intended comparison. For a workflow restricted to default-branch dispatch, a disposable fixture controller can place a selected revision on its isolated default branch before dispatching.

The bridge reads actual GitHub workflow and job conclusions, downloads artifacts for a specific run, checks the OCI manifest's config digest and gathers ready containers' runtime image IDs from Kubernetes. A gameplay probe places a new match and observes a committed tick. The bridge uses the placement's simulation address to identify the serving pod. Clusters exposing only a local configuration image ID can supply their CRI-to-manifest observation through `running_images`.

GitHub-hosted jobs expose immutable artifacts after upload. Tests that exercise mid-job failures use an instrumented disposable runner. Set `runner_control_url` and optionally `runner_token_env` in the bridge settings, or supply a replacement release channel. The fixture controller can implement the operations below. All transport payloads are ordinary JSON and contain raw controls and observations.

| Operations | Runner contract |
| --- | --- |
| `dispatch`, `await_pause`, `resume`, `cancel`, `await_run` | Start the actual workflow at the requested revision with dispatch inputs and actor. Optional `pause_before` identifies an actual stage barrier. Return an attempt ID, observe the named barrier and resume or cancel it. A completed run returns `attempt`, `conclusion` and per-stage job results. |
| `artifact`, `put_artifact`, `remove_artifact`, `truncate_artifact`, `artifact_size` | Read or change bytes in the selected attempt's workspace at its barrier. Small artifacts use base64. Image truncation operates in place in the isolated download directory. |
| `image_archive_info`, `replace_image_archive` | Inspect the actual archive's tag and config digest or substitute the specified rebuilt archive. |
| `route`, `candidate_route`, `skip_step` | Change a specific network connection or comparison endpoint, or skip a workflow step through the scheduler. The case subsequently observes the real job and running canary. |
| `retag`, `publications`, `deployments` | Change a disposable tag mapping or read actual registry publication and activation events attributed to a workflow attempt. |
| `process_health`, `player_probe` | Return role readiness and perform an actual placement or observer call from a player endpoint. Placement returns the decoded response. Observer returns received frames and any transport error. |
| `credential_access`, `fixture_markers`, `operator_evidence` | Return issuance audit events, harmless seeded marker strings, and externally available evidence texts. |
| `release_record`, `deployed_version` | Read deployed version, manifest digest, reference revision, approved capture digest and comparison result from the actual release record. |

Use `controller_operations` to direct operations such as pre-upload artifact reads to the runner instrument. A missing runtime or instrument leaves the corresponding case unavailable and makes the runner return a nonzero exit status.
