# Verify the migration

The frozen monolith has two test entry points. GoogleTest exercises native geometry and collision routines. The Carbon-hosted Python suite drives the Ballpark, movement, visibility and network update APIs. The distributed acceptance suite drives the public interfaces of a candidate and observes what its clients receive.

## Run the original tests

Use the frozen revision and the Carbon dependencies in its build instructions. From a configured build directory, build the test executable and run CTest. CTest starts the Python suite with the Blue interpreter and the module search path configured by the original CMake project.

```sh
cmake --build . --config Release
ctest -C Release --output-on-failure
ctest -C Release -R '^PythonTests$' --output-on-failure
```

GoogleTest accepts a suite and case filter such as `--gtest_filter=Constructor.DefaultConstructor` on the built `DestinyTest` executable. The Python inventory gives each test's full package, class and method. The native runtime must load the Destiny extension built for the chosen configuration.

## Run the acceptance suite

From the current checkout, list the registered scenarios, audit their roadmap coverage, then connect a disposable target and save the result. Python 3.11 or later runs the acceptance driver. The target can implement its public contracts in another language.

```sh
python3 tests/e2e/run.py --list
python3 tests/e2e/run.py --audit
python3 tests/e2e/run.py --profile /path/to/disposable-lab.json --category command_receipts_and_ordering --report receipts.json
python3 tests/e2e/run.py --profile /path/to/disposable-lab.json --report acceptance.json
```

Each category page includes a selection command, its fixture requirements and the source of every assertion. Use `--name` with an exact case identifier to reproduce a single result. Multiple `--profile` arguments combine adapters with deployment-specific addresses and credentials. Use the per-category setup guide to prepare the required instruments.

A **pass** records that the selected scenario's assertions succeeded on that target and configuration. A **fail** records an assertion, transport or execution error. An **unavailable** result identifies a required instrument or target capability the selected run could not exercise. A **missing** result identifies a roadmap entry without a registered implementation. The runner exits unsuccessfully for these last three statuses. The audit checks registration. For execution evidence, review the selected cases and statuses in the JSON report.
