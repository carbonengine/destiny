# Josh migration pipeline audit — 2026-12-03

## Scope

Source inspected: `Import-CarbonGrpc.ps1`, `Test-CarbonGrpc.ps1`, their test suite and the independent Git-mechanics fixture. The pipeline imports a nested `carbon-grpc` history as an ordinary directory in Destiny while preserving parentage; it does not rewrite Destiny history.

## Findings and changes

| Severity | Prior condition | v3 mitigation | Remaining risk |
| --- | --- | --- | --- |
| Critical | The prior script **refused to execute when checked into Destiny**. | Repository-local scripts are supported, and `-PublishPipeline` makes an explicitly scoped commit. | The operator must select the correct Destiny checkout. |
| High | `-CommitPending` stages all otherwise unignored files in Destiny. | `-PublishPipeline` publishes only an explicit manifest; checkpoint mode screens sensitive-looking filenames and requires confirmation. | Path screening cannot detect all secrets, and `-NonInteractive` bypasses human confirmation. |
| High | Failure after moving `carbon-grpc/` required manual restoration. | Auto-restore only before the merge, if no destination exists and no merge is in progress. Backup and Git bundles persist in every case; the original Git index is also snapshotted for manual recovery. | Abrupt termination (SIGKILL/power outage) still needs manual recovery guided by state and backups. |
| High | No deterministically reproducible mid-migration failure tests. | Test-only fault points at every destructive boundary, with pre/post-state assertions. | Tests must execute on a real PowerShell + Josh host; offline Python tests cannot cover PowerShell runtime. |
| Medium | Logs can accidentally be placed inside the checkout. | Rejects an in-repository log root before creating the directory. | Transcripts/traces can contain absolute paths, user identities, and Git remote URLs; review before sharing. |
| Medium | Gitlink pointers to nested repos could accidentally be committed. | Scoped publishing, gitlink guard and source-tree equality checks. | Application functionality still needs project-specific build/E2E validation. |
| Medium | Retry behavior not documented. | Dedicated publish mode is idempotent and Git-integrity checks guard repeated migration. | `-Apply` after success still refuses (rather than repeating a merge); this is deliberate. |

## Formal safety properties

1. `-PublishPipeline` commits only eight explicitly whitelisted toolkit files and leaves unrelated staged changes intact. (The publication manifest is authoritative.)
2. A normal push (never `--force`) is opt-in. Non-fast-forward push rejection is preserved.
3. Original Destiny history is an ancestor of the final result; Josh-imported commits are included as ancestors after merging.
4. The imported source tree must equal `carbon-grpc`'s original committed tree by Git object ID.
5. The original source `.git` is kept as a backup when the import completes. On a pre-merge failure, it is restored only if filesystem and Git state make that safe.
6. Preparation alone cannot change `distributed-dev` or the nested source working directory.
7. Test-only fault injection is disabled unless `DESTINY_JOSH_TEST_FAULTS=1` is deliberately set.

## Limitations

- This deliverable is **not a validated migration on the user's actual Destiny checkout**. Runtime Josh/Pester tests must pass there first.
- The offline Python fixtures reproduce *Git* operations and cannot substitute for a real Josh transformation.
- Git `bundle` protects committed objects (and the separate `destiny-index-before.bin` captures index state), **not** unsaved editor buffers or arbitrary ignored/untracked files. The nested source must be clean; its HEAD and cleanliness are checked again before the filesystem move. Destiny changes are checkpointed only with `-CommitPending`.
- Noninteractive apply/commit/push should be reserved for disposable test repositories or tightly controlled automation. `-NonInteractive` is an explicit opt-out from confirmation.
- `-CommitPending` is broad by design. For smallest blast radius, publish the toolkit separately before migration, inspect `git status`, then run migration without `-CommitPending` once unrelated work is committed.
- No dependency installation, Git action, or full application build has been executed on the user's live Destiny repository in this chat.

## Verification matrix

See `README.md` for test commands. The Pester suite includes repository-local publication, secret exclusion, idempotency, rejected push, delayed faults before/after source move, source auto-restore, post-merge recovery state, source/branch preflight checks, and state and trace persistence.
