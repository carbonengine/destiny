# Gameplay conformance

The 12 gameplay categories drive an isolated process through one public NDJSON channel. The driver sends input and reads positions, velocities, modes, membership, clock values, geometry queries and callback arguments. All assertions run in the test process. A candidate may implement the channel in any language.

## Run with Carbon

Set `DESTINY_E2E_CARBON` to an installed `destiny-native` executable, or set `DESTINY_E2E_CARBON_ROOTFS` to a complete Linux filesystem containing `/opt/destiny-native` to use Bubblewrap. The client curve tests also use the Carbon SDK headers and a C++ compiler. Build the public curve consumer against the SDK and the runtime being tested.

```sh
tests/e2e/gameplay/build-curve-observer.sh "$CARBON_SDK" "$CARBON_RUNTIME/lib" /tmp/destiny-curves.so
export DESTINY_E2E_CURVE_OBSERVER=/tmp/destiny-curves.so
python3 tests/e2e/run.py --profile tests/e2e/gameplay/profile.json --category fixed_ticks_and_client_interpolation
```

The sample profile uses the channel name `gameplay`. Replace its `argv` with the candidate's command to use another implementation. Each case starts a fresh process. Carbon's callback host uses the real event scheduler. The curve observer calls the public `ITriVectorFunction` and `ITriQuaternionFunction` interfaces that a rendering client consumes.

## Transport

Write one JSON object per line to stdin. Return one flushed JSON object per request on stdout, either `{"result":value}` or `{"error":{"code":"...","message":"..."}}`. Use stderr for diagnostics. A successful void operation returns null. Keep item IDs and clock values as signed 64-bit integers. Coordinates and velocities use metres and metres per second. Quaternion component order is X, Y, Z, W. Range scan order is unspecified unless the operation explicitly returns a sequence such as a trace. Use an object like `{"number":"nan"}` for the nonfinite control inputs in the error cases.

Each request contains `op`. Most also contain `park`, a caller-selected park name that defaults to `main`.

| Operation | Input | Result |
| --- | --- | --- |
| `new` | Optional `master` (default false) and `interval` in ms | Replace this named park. A new park is paused at tick and time zero. An omitted interval uses the legacy default. |
| `release` | Park name | Release that park and retained handles. |
| `spawn` | `id`, with optional `mass` (1e6), `radius` (2), `speed` (100), `pos`, `vel` (both three zeros), `free`, `interactive` (both true), `global`, `massive`, `junk` (false), `agility`, `fraction` (1), `max_spin` (2), `angular_agility` (1) | Actual assigned ID. Negative and zero requests use the park's normal ID allocation. |
| `call` | Public `method`, positional array `args` and optional `ball` ID or retained `handle` | Method result. An omitted subject calls the park. |
| `action` | Server host action `method` and `args` | Apply that action's queued native operations in order before returning. Used for forcefield and angular controls. |
| `get`, `set` | Same optional subject. Read `fields` array or write `values` object | Ordered field values, or null for a write. Child-shape lists contain the public child IDs. Dictionary keys are strings. |
| `step` | Optional `count` (1) | Completed tick after exactly that many fixed steps. |
| `trace` | `count`, `ids`, `fields` | One row per completed fixed step. Each row has an ordered field array per requested ID, or null after that ID disappears. |
| `host_time` | Optional IANA `timezone` and integer `unix_seconds` | Apply the supplied host time or timezone and return the actual local date (ISO 8601) and UTC offset in seconds. |
| `clock` | `milliseconds` | Advance the host simulation clock by this delta and dispatch a host frame. The first pump primes a started legacy park. Return the completed tick number. |
| `sample` | `ball` and absolute `timestamp` in 100 ns units | Pair of relative rendered XYZ position and rendered XYZW orientation. Use the actual client display curves at the supplied time. |
| `membership` | Park name | Run the ordinary host bubble update for the current tick, including delivery of public transitions. |
| `events` | Park name | Drain pending callback work and return ordered events since the previous read as `[tick_at_delivery,owner_or_null,event_name,arguments]`. The callback arguments preserve the authoritative tick for asynchronous warp events. |
| `watch` | `event`, optional `ball` owner, `action` request | On the next matching callback execute one nested operation inside the callback. Report `callback_result` with `[event,value]` or `callback_error` with the exception class. Nested `{"op":"raise"}` raises an observer error. |
| `settings` | Optional `reset`, `values`, `fields` | Restore global defaults when requested, apply changed public settings and return requested fields as a mapping. |
| `ids` | Park name | Sorted IDs actually present in the park, including moribund objects still awaiting removal. |
| `retain`, `detached` | `handle` and, for `retain`, a live `ball` | Keep a public ball handle or create an unattached ball. Record its missing-park callback as `BallNotInPark`. |
| `save`, `load` | `load` takes `bytes` | Save the public trusted full-state stream as base64, or load that stream into the named park. |
| `memory_budget` | `additional_bytes` | Enforce a process allocation ceiling above current virtual size and return the actual allowance in bytes. The Carbon reference uses the Linux address-space resource limit. |

## Public methods

Method names on the wire identify behavior. Public adapter implementations may translate them to equivalent game operations. Distances labeled as surface distances subtract both ship radii. Times read as `time` use 100 ns units. `currentTime` counts completed physics steps.

| Park methods | Positional parameters and returned observations |
| --- | --- |
| `Start`, `Pause`, `ClearAll`, `GetCurrentEgoPos` | No arguments. The last returns the current ego's absolute interpolated XYZ coordinates. |
| `ConfigureFixedTicks`, `AdjustTimes` | An interval in ms, or a signed clock adjustment in 100 ns units. |
| `GotoPoint`, `GotoDirection`, `SetBallPosition`, `SetBallVelocity` | Ship ID followed by three coordinates or components. |
| `SetBallMass`, `SetBallRadius`, `SetBallAgility`, `SetMaxSpeed`, `SetSpeedFraction`, `SetBallFree`, `SetBallInteractive`, `SetBallMassive`, `SetBoid` | Ship ID and the new scalar or flag. |
| `Stop`, `SetBallRigid`, `UncloakBall`, `RemoveProximitySensor` | Ship ID. |
| `SetBallTroll`, `RemoveBall`, `CloakBall` | Ship ID and respectively the petrification delay in ticks, optional removal delay, or cloak mode. |
| `FollowBall`, `Orbit` | Subject, target and requested surface separation. |
| `WarpTo`, `EntityWarpIn` | Ship ID and destination XYZ. WarpTo also takes optional arrival range (m) and warp factor. EntityWarpIn takes the warp factor. |
| `SetBallAngularVelocity`, `SetBallRotation` | Ship ID followed by XYZ radians/s or a quaternion XYZW. |
| `LoadFormations`, `SetBallFormation`, `FormationFollow` | Array of `[name,[XYZ offsets…]]`. Alternatively, leader and formation index. Alternatively, follower, leader and slot. |
| `GetFollowers`, `GetRemoteFollowers` | A leader ID, or no arguments. Return the matching ship IDs. |
| `LaunchMissile`, `MissileFollow`, `AddMushroom` | Missile, target, owner, aimed and massive flags. Alternatively, missile, target and owner. Alternatively, owner, range and duration in seconds. |
| `AddProximitySensor`, `SetNotificationRange`, `SetTargetTracking` | Owner, radius, period in seconds, optional shuffle and interactive-only flags. Alternatively, ship and radius. Alternatively, ship, target and radius. |
| `InitializeBubbles` | Optional ship ID to initialize individually. |
| `GetBallIdsInRange`, `GetBallIdsAndDistInRange` | Source ID and radius, or XYZ and radius. Return IDs or `[squared_center_distance,id]` pairs. |
| `GetBallIdsInRangeOfTriangle`, `GetBallIdsInCapsule`, `GetBallIdsInCone` | Source, two XYZ triangle offsets and range. Alternatively, source, XYZ end offset and radius. Alternatively, source, XYZ end offset and cone half-angle in radians. All return intersecting IDs. |
| `ScanCone` | Source ID, angle in radians, range, XYZ unit direction. Returns visible IDs in the cone. |
| `GetCenterDist`, `GetSurfaceDist`, `CheckVisibility` | Source and target. Return metres, metres, or an occluding ID (0 for a clear segment). |
| `GetAccuracy` | Source, target, optimal range, falloff, tracking speed, target signature and optimal signature. Returns chance, surface distance and angular speed. |
| `GetBoxKey`, `GetBallBoxKeys` | Level and XYZ for a point key. Alternatively, a ball ID for the occupied `[level,ix,iy,iz]` keys. |
| Ball methods `AddMiniBall`, `AddMiniCapsule`, `AddMiniBox` | Local center XYZ and radius. Alternatively, endpoints XYZ and radius. Alternatively, local corner XYZ and three edge vectors, each XYZ. |
| Ball methods `ReserveFormationSlot`, `FreeFormationSlot` | No arguments to reserve and return the next slot (−1 when unavailable), or the slot index to release. |
| Ball methods `GetRotatedVector`, `ApplyImpulsiveForceAtPosition` | One XYZ vector to rotate. Alternatively, force XYZ and application point XYZ relative to the center. |

The server action names are `set_ball_harmonic(ship,harmonic,corporation,alliance,is_forcefield)`, `set_ball_angular_velocity(ship,wx,wy,wz)`, `set_ball_rotation(ship,x,y,z,w)` and `set_ball_angular_agility(ship,value)`. The callback vocabulary is `DoProximity`, `DoRange`, `DoTargetTracking`, `DoCollision`, `DoModeChange`, `DoPreTick`, `DoPostTick`, `DoBubbleTransitions`, `OnActivatingWarp`, `OnDeactivatingWarp` and `OnExitWarp`.

Assertions use analytic motion, mirrored or independently controlled scenes, exact IDs and events, or fixed coordinates from the reference encounter. Comparisons name their tolerances in the case. The common numeric default is 1e-6 absolute and 1e-7 relative. The rotating-box and warp trajectories pin individual components and intermediate ticks so a correct final position alone cannot pass.
