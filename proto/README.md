# Destiny distributed simulation API

Matchmaking places every group of balls that can affect one another in the same tick in **one authoritative Ballpark on one worker**. That worker runs physics and any gameplay callback whose result can change the tick. For example, a collision, the damage it causes and the resulting destruction all resolve locally. Replication reads the committed outcome.

| Service | Caller | Contract |
| --- | --- | --- |
| [MatchmakingService](carbon/destiny/v1/matchmaking.proto) | Trusted gameplay services and the scheduler | Place groups together, resolve ownership, relocate a whole match and retire a drained one |
| [SimulationService](carbon/destiny/v1/simulation.proto) | Gameplay services and replication workers | Apply typed ball commands and stream committed ballpark state |
| [ReplicationService](carbon/destiny/v1/replication.proto) | Session gateways | Stream the visible state for an authorized observer ball |

## Match before enabling an interaction

An **affinity key** names a group that must share a ballpark. Keys are stable, opaque, case-sensitive strings scoped to a solar system. Trusted gameplay code supplies all relevant keys before admitting participants or enabling a transition. Use `public` for open space where objects can meet freely. An encounter can have its own key when game rules guarantee isolation. Balls in different visibility bubbles can still affect each other as they move.

For example, this `PlaceTogetherRequest` admits a fleet into open space.

```textproto
solar_system_id: 30000142
affinity_keys: "public"
affinity_keys: "fleet-42"
```

A later request containing `fleet-42` and `escort-7` must select the same ballpark, even if another worker has more capacity. `PlaceTogether` handles overlapping requests atomically.

| Current bindings for the requested keys | Matchmaker result |
| --- | --- |
| All unbound | Choose a worker, create a match and bind every key once the owner is ready. |
| Bound keys name one match | Bind any additional keys there and return the placement. |
| Bound keys name different live matches | Return `FAILED_PRECONDITION` and preserve every binding. Keep the proposed interaction inactive. |
| Insufficient capacity on one eligible worker | Return `RESOURCE_EXHAUSTED` for the whole request. |

V1 supports joining a live match and moving a whole match to another worker. To bring two already active, isolated encounters together, drain and retire one at a safe gameplay boundary and match again before re-entry. Use a shared key from the outset for continuously interacting space.

## Discover service bindings

The `simulation_endpoints` and `replication_endpoints` in a `Placement` advertise service origins by binding. Choose `grpc` for generated gRPC clients or `http-protojson` for HTTP clients. Send HTTP requests to `{origin}/rpc/{fully-qualified-service}/{method}` using Protobuf JSON. The HTTP streaming methods return newline-delimited JSON.

The original `simulation_target` and `replication_target` fields continue to advertise the same gRPC targets and serve as the gRPC fallback when talking to an earlier v1 server. Refresh the placement after ownership changes.

## Apply a command

1. Use the simulation target and `MatchAuthority` from the placement. Send `ApplyCommand` with a fresh 16-byte command ID. For spawn, name the admitted affinity key and explicitly supply the native object ID. Zero requests an allocated, replicated non-item ID.
2. The owner orders pending commands before the next evolution step. It validates each against the state left by earlier commands. Follow and orbit require a distinct, live, uncloaked target with the same current bubble ID. A state-dependent rejection returns `FAILED_PRECONDITION`.
3. Commit the new engine **and gameplay** state, command outcomes and replication data under the current ownership epoch. Publish external effects only from committed records. Success returns the actual ball reference, the committed tick and the command's order within that tick.
4. After a lost reply, retry using the same command ID. Deduplicate by authenticated caller, logical match ID and command ID for the lifetime of the match. Concurrent duplicates share one outcome. Compare the decoded command including field presence. Different input under the same ID returns `ALREADY_EXISTS`. Preserve the original receipt or terminal rejection across failover. Routing and transient errors leave the command retryable.

A ball reference pairs Destiny's signed 64-bit ID with a positive generation. Spawning an already live item ID returns `ALREADY_EXISTS`. After removal it can re-enter under the same ID with a higher generation. Validate both parts of every reference on use. A destroyed or moribund ball leaves the logical state at the removal tick, even if native cleanup completes later. A stale reference returns `NOT_FOUND`.

## Ownership and retirement

`RelocateMatch` compares the expected authority and moves the whole match at a tick boundary. The matchmaker advances the epoch whenever ownership changes, including worker restarts. Fence **every tick commit** atomically against the current assignment. Recover the committed engine and gameplay state, tick, ID and generation allocators, and command outcomes before publishing the replacement route. Uncommitted calls can return `UNAVAILABLE` and retry under the new authority. A stale epoch returns `FAILED_PRECONDITION`. Resolve the affinity key again, including after a lost relocation reply. A new match ID requires a fresh admission decision.

A placement supplies a route. Command admission reserves work against retirement. `RetireMatch` orders atomically with placements, command admission and tick commits. A live ball or admitted command causes `FAILED_PRECONDITION`. If retirement wins, it fences the writer, releases the keys and ends the streams. A racing spawn must match again. Repeating retirement for the same retired authority succeeds. Match IDs are never reused.

## Replicate a committed tick

`WatchBallpark` feeds trusted replication workers. It includes bubble membership, cloak and global visibility for live replicated balls. Exclude engine-private IDs below `DSTLOCALBALLS` (−1073741824). `WatchView` binds the authorized session to one ego ball and generation. Include the ego itself and each uncloaked ball that is global to the match or shares the ego's assigned bubble. Recompute the set when the ego moves, including stationary balls entering or leaving its view. Destruction of the ego ends its subscription with `NOT_FOUND`.

Both streams use these rules.

- Omit `after_tick` to receive a snapshot at a single committed tick. A present value, including zero, requests deltas starting at the following tick. Emit a delta for every tick, including empty ones.
- Chunk each snapshot or delta into ordered messages of at most 1 MiB of serialized protobuf each. Repeat the authority, tick, interval and kind. Start chunk indices at zero and end every frame with `final_chunk`, including an empty frame.
- Install a frame atomically after its final chunk. A snapshot replaces the entire set and has no removals. A delta removes old ball references and upserts complete observations. Each reference appears at most once in the frame. Removal and re-entry under the same item ID carry different generations.
- On disconnect discard the partial frame and resume from the last fully installed tick for that match, epoch and ego. Start a new snapshot on a gap, a scope change or `OUT_OF_RANGE` for expired history or a future cursor. A lagging replica catches up or returns `UNAVAILABLE`. On reassignment, resolve again before subscribing.

These streams carry observations for rendering and downstream reads. Recovery also needs private engine data such as pending effects and collision state. The worker owns that persistence boundary.

## Wire mapping and evolution

Positions and linear velocities use doubles in ballpark coordinates, in metres and metres per second. Tick zero is the initial state. Tick N follows N simulation steps. The header includes the configured interval in milliseconds. Map native movement modes by name because native `DSTBALL_GOTO` is zero and wire zero means unspecified. [Shared wire types](carbon/destiny/v1/ballpark.proto) · [Native mode definitions](../src/IDstConstants.h)

Reject malformed identifiers, non-finite numeric inputs, missing required messages and unset or unsupported command alternatives with `INVALID_ARGUMENT`. Validate magnitudes against the engine's representable operating range before accepting a command. A movable ball requires positive mass. Use `NOT_FOUND` for an unknown affinity or ball and `UNAVAILABLE` during recovery. Authenticate callers and authorize their command or view before returning state.

Grow v1 additively. Reserve removed field names and numbers, and introduce a new package for incompatible semantics. [Protobuf evolution rules](https://protobuf.dev/programming-guides/proto3/#updating) · [gRPC status codes](https://grpc.io/docs/guides/status-codes/)

The native server applies queued actions before evolution and publishes visibility updates after the tick. The RPCs provide a typed observer protocol. The existing Blue client stream has its own serializer. [Ballpark](../src/Ballpark.cpp) · [Native stream](../src/Thunkers.cpp) · [Server ticker](../python/destiny/net/server/_ticker.py) · [Update batcher](../python/destiny/net/server/_parkupdatebatcher.py)

## Compile and check

Run the contract checks from the repository root with Python 3 and a `protoc` that supports proto3 optional fields.

```sh
python3 -m unittest discover -s proto/tests -v
```

Use `proto` as the import root for code generation. To produce a descriptor set from the repository root, run

```sh
protoc -I proto --include_imports --descriptor_set_out=destiny-v1.pb \
  proto/carbon/destiny/v1/ballpark.proto proto/carbon/destiny/v1/matchmaking.proto \
  proto/carbon/destiny/v1/simulation.proto proto/carbon/destiny/v1/replication.proto
```

The Buf module lives in this directory. Run `buf lint` here. After the first release, compare edits against its module or descriptor with `buf breaking --against <baseline>`.
