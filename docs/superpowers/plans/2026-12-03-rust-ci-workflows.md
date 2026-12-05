# Rust-based Destiny workflows (implementation plan)

Goal: preserve the existing verification and promotion stages, while making PowerShell a launcher only, moving orchestration into Rust source stored alongside `.github/workflows/*.yml`, running a full pre-push check locally, and storing release executables in Git.

1. **Contracts and tests.** Write Rust integration tests for stage dispatch, shell rejection, GitHub output validation, negative controls and path handling. Run these against the chosen toolchain before deployment.
2. **Common runtime.** Implement direct process spawning, timeouts, command logging, binary hash verification, JSON output, secure temp dirs, cleanup guards and bounded task parallelism.
3. **Rust pipelines.** Port documentation, acceptance contract, shadow differential and negative control, Kind/Agones smoke, on-cluster acceptance, and the canary verification/promotion gates.
4. **GitHub interface.** Reduce YAML run blocks to a single native executable invocation with `pwsh` as default. Keep existing action setup, permissions, artifacts and approval conditions.
5. **Local installation.** Provide a PowerShell setup script that builds with optimized Cargo flags on the developer's Linux machine, verifies binaries, stages artifacts, and installs a versioned Git `pre-push` hook. Do not silently run `git push` or sign/deploy.
6. **Verification.** Run Rust format, Clippy, tests, release build and static workflow checks. Confirm the full local Docker/Agones/differential suite and checksum manifest before applying to the working repository. Keep source + binaries in one commit.

Constraints: GitHub requires `.yml` workflow metadata; Rust cannot replace the YAML trigger format. Git hooks are local and require installation. GitHub-hosted binaries must match runner architecture; deployment must never execute from a PR branch or unverified artifact. Build/reproduction artifacts require a trusted local Rust toolchain, not this remote sandbox.
