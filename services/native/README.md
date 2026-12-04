# Native simulation runtime

The worker starts a Carbon `exefile` process, loads `_destiny.so` through Blue, and advances a master `destiny.Ballpark` once per committed tick. A fresh process can recover a match by resetting its park and replaying its ordered commands at the same tick interval. The adapter uses the engine's default configuration and clock, with the time supplied explicitly by `StepFixedTick`. The supported commands do not shuffle proximity sensor timing.

## Build on Linux x86-64

Run the existing native Release build and test workflow from the repository root. Set `DESTINY_NATIVE_BUILD_DIR` when pointing the source launcher at that build. If the dependencies live in a different vcpkg prefix, set `DESTINY_NATIVE_DEPENDENCY_DIR` to the `x64-linux-release` directory.

```sh
pwsh -NoProfile -File tools/Build-Destiny.ps1
export DESTINY_NATIVE_BUILD_DIR="$PWD/.cmake-build-x64-linux-release"
python3 services/native/test_driver.py
```

To stage a relocatable bundle on the same Linux distribution, install `patchelf` and run the packager.

```sh
services/native/package-runtime.sh "$DESTINY_NATIVE_BUILD_DIR" build/native-runtime
unset DESTINY_NATIVE_BUILD_DIR
build/native-runtime/bin/destiny-native --python -c 'import destiny; print(destiny.Ballpark().currentTime)'
```

## Build the container

```sh
docker build --platform linux/amd64 -f services/native/Dockerfile -t destiny-native:local .
```

The image entrypoint is `/opt/destiny-native/bin/destiny-native`. Pass `--python` to run a script in the same Carbon interpreter. The image compiles the pinned Carbon dependencies, runs the legacy C++ and Python test suites, and tests the packaged adapter.

## Worker protocol

Send a reset line containing `op`, `solar_system_id` (int64 decimal string) and `tick_interval_ms`. Then send one line containing `op` set to `tick` and `commands` in application order. Command objects use Protobuf JSON. The service validates authority and command IDs before sending the batch.

Each response contains `tick` (uint64 decimal string), one `outcomes` entry per command, all replicated `records` at the tick boundary, and `live_ball_count` including native private balls. Outcomes contain either `ball` or a gRPC `code` and `message`. An uncaught native or adapter failure terminates the process. Diagnostics go to stderr.

## CachyOS runtime

The project-owned native build and runtime stages now use the official headless CachyOS base. Development packages, system Python and PowerShell stay in the builder. The runtime includes only the packages needed by the native Carbon bundle, without Tk or other desktop GUI packages. Rebuild and validate this rolling-release image for dependency and ABI compatibility when upstream CachyOS changes.
