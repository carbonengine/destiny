# Destiny carbon-grpc → ordinary source directory (Josh, v3)

This PowerShell 7.4+ toolkit preserves carbon-grpc's committed Git history by using `josh-filter :prefix=carbon-grpc` and an ordinary Git merge into Destiny's `distributed-dev` branch. It **does not** use a submodule or force-push. It **does not** rewrite Destiny's existing commits.

## Install in the Destiny repository — now supported

Place **the complete contents of this package** in:

```text
/home/astral/Projects/000 - Fenris Creations Projects/destiny/tools/destiny-josh-migration/
```

This must contain the `.ps1` scripts, `.py` regression files, `README.md`, `AUDIT.md`, and `.gitignore`. If an older `destiny-josh-migration/` exists under the repository root, you may keep it temporarily for comparison, but **move it outside Destiny before `-Apply`** when running this v3 toolkit from `tools/`. The apply phase refuses to accidentally checkpoint a duplicate old pipeline. A single up-to-date toolkit may also live at the root-level `destiny-josh-migration/` if you prefer. Do not mix v2 and v3 scripts when publishing.

```powershell
$repo = '/home/astral/Projects/000 - Fenris Creations Projects/destiny'
Set-Location (Join-Path $repo 'tools/destiny-josh-migration')
```

## Run the expanded test suite before making changes

```powershell
./Test-CarbonGrpc.ps1 -Bootstrap
```

This installs Pester 5 and the binary `josh-filter` from `josh-cli` (tag `r26.08.28`) if absent. It runs the Pester integration suite with a real Josh binary plus Python Git-fixture/installer regression checks, saving results under `~/.local/state/destiny-josh-migrations/tests`. The tests use disposable repositories; they do not touch the live Destiny branch.

## Commit and optionally push the pipeline itself

```powershell
# Safe even if Destiny has unrelated staged files or a staged carbon-grpc gitlink:
./Import-CarbonGrpc.ps1 -RepoPath $repo -PublishPipeline

# If satisfied, publish that commit to GitHub. Does not publish source migration:
./Import-CarbonGrpc.ps1 -RepoPath $repo -PublishPipeline -Push
```

Only an explicit allowlist of migration scripts/tests/docs is staged and committed with `git commit --only` (other staged changes remain staged). Adjacent ZIPs, artifacts, and `.env` files are not included. `-Push` uses a normal fast-forward push to `origin/distributed-dev`; it never force-pushes. The branch must be `distributed-dev`.

## Prepare and apply the source import

```powershell
# No working tree/index changes; makes a reviewable recovery ref and bundles:
./Import-CarbonGrpc.ps1 -RepoPath $repo

# After reviewing output, apply. Avoid -CommitPending if work can be precommitted separately:
./Import-CarbonGrpc.ps1 -RepoPath $repo -Apply -CommitPending

# When ready, push normally:
git -C $repo push -u origin distributed-dev
```

The `-CommitPending` option is **broad**: it checkpoints staged and unstaged Destiny files, except the nested source and `target/`. It rejects staged Git links, `target/` paths, and sensitive-looking filenames. A human review prompt is presented unless `-NonInteractive` is provided. If you have other staged artifacts (e.g. vendored executables), inspect the staged diff carefully before approving. To avoid a broad checkpoint, commit those other files manually and run `-Apply` without `-CommitPending`.

The nested `carbon-grpc` repository must be clean (`git status --porcelain -uall` empty). Its `.git` must be a directory, not a linked worktree. The imported directory remains at the repo root, `carbon-grpc/` (not `src/carbon-grpc/`); it is an **ordinary tracked source directory**. Changing its location requires a separately reviewed migration.

## Logs, recovery, and failure injection

Each pipeline execution writes a run directory under:

```text
~/.local/state/destiny-josh-migrations/run-<timestamp>-<id>/
```

Key artifacts: `pipeline.log`, `console-transcript.log`, `git-trace.log`, `git-trace2.jsonl`, `git-performance.log`, `state.json`, `destiny-index-before.bin` (if the index existed), recovery `.bundle` files, a scratch checkout, and (after apply) `source-directory-backup/carbon-grpc/`. **Do not move logs into Destiny** or commit them. These traces may contain repository paths and URLs.

If a fault occurs before merge after the source directory is moved, the pipeline attempts to restore the nested source automatically. If the merge already completed or entered a conflicted state, it preserves files and prints recovery instructions instead of resetting commits. Consult the most recent `state.json` and confirm `git status` before making any manual recovery changes. Do not delete the backup directory or the ref `migration/josh-carbon-grpc-*` until you have verified the published result.

Fault injection is for tests only. Set `DESTINY_JOSH_TEST_FAULTS=1` before passing `-FaultAt <point>`; never enable it in normal production runs. The tests cover this.

## Verification scope

- Offline Python regression tests: `python3 ./InstallerContract.Tests.py` and `python3 ./GitMechanics.Tests.py`.
- Real PowerShell + Josh integration tests: `./Test-CarbonGrpc.ps1 -Bootstrap`.
- Additional application-level build and E2E tests are **not** automatically run by this migration toolkit.
- See [AUDIT.md](AUDIT.md) for audited risks and remaining limitations.
