#requires -Version 7.4
<#
.SYNOPSIS
  Imports a nested carbon-grpc Git repository into Destiny as ordinary files,
  retaining its committed history with Josh (josh-filter :prefix=carbon-grpc).
.DESCRIPTION
  By default creates a reviewable import branch without changing distributed-dev.
  -Apply installs the import onto distributed-dev, after protecting carbon-grpc
  in an external backup. -CommitPending permits a separate checkpoint commit
  for other staged/unstaged Destiny changes. -PublishPipeline commits ONLY the
  repository-local migration toolkit files, preserving unrelated staged changes.
  -Push is opt-in for both -Apply and -PublishPipeline.
  Each run produces persistent logs, Git Trace2, backups and state in LogRoot.
.EXAMPLE
  ./Import-CarbonGrpc.ps1 -RepoPath '/home/astral/Projects/000 - Fenris Creations Projects/destiny'
.EXAMPLE
  ./Import-CarbonGrpc.ps1 -RepoPath '/home/astral/Projects/000 - Fenris Creations Projects/destiny' -Apply -CommitPending
#>
[CmdletBinding(SupportsShouldProcess=$false)]
param(
    [string]$RepoPath = '.',
    [ValidatePattern('^[a-zA-Z0-9._/-]+$')][string]$TargetDirectory = 'carbon-grpc',
    [string]$ExpectedBranch = 'distributed-dev',
    [string]$LogRoot = (Join-Path $HOME '.local/state/destiny-josh-migrations'),
    [string]$JoshTag = 'r26.08.28',
    [string]$JoshFilterPath = '',
    [switch]$SkipInstall,
    [switch]$Apply,
    [switch]$PublishPipeline,
    [switch]$CommitPending,
    [switch]$Push,
    [switch]$NonInteractive,
    [string]$PendingMessage = 'chore(destiny): checkpoint pending changes before carbon-grpc import',
    [string]$PipelineMessage = 'chore(tooling): track Josh migration scripts and tests',
    [string]$FaultAt = ''
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$script:Stage = 'initializing'
$script:TranscriptStarted = $false
$script:LogFile = ''
$script:RunDir = ''
$script:SourceMoved = $false
$script:SourceBackup = ''
$script:MigrationRef = ''
$script:Repo = ''
$script:IndexBackup = ''
$script:FailureAt = ''
$script:OldGitTrace = $env:GIT_TRACE
$script:OldGitTrace2 = $env:GIT_TRACE2_EVENT
$script:OldGitPerformance = $env:GIT_TRACE_PERFORMANCE
$script:OldGitPrompt = $env:GIT_TERMINAL_PROMPT
$script:OldRustLog = $env:RUST_LOG

function Write-Log {
    param([string]$Message, [string]$Level = 'INFO')
    $line = '{0} [{1}] [{2}] {3}' -f (Get-Date).ToUniversalTime().ToString('o'), $Level, $script:Stage, $Message
    Write-Host $line
    if ($script:LogFile) {
        [System.IO.File]::AppendAllText($script:LogFile, "$line`n")
    }
}
function Save-State {
    param([string]$Stage)
    $script:Stage = $Stage
    $state = [ordered]@{
        utc = (Get-Date).ToUniversalTime().ToString('o')
        stage = $Stage
        failure_origin = $script:FailureAt
        repository = $script:Repo
        source_backup = $script:SourceBackup
        index_backup = $script:IndexBackup
        source_moved = $script:SourceMoved
        import_ref = $script:MigrationRef
        apply_requested = [bool]$Apply
        push_requested = [bool]$Push
    }
    ($state | ConvertTo-Json -Depth 4) | Set-Content -LiteralPath (Join-Path $script:RunDir 'state.json') -Encoding utf8
    Write-Log "Stage: $Stage"
}
function Invoke-Native {
    param(
        [Parameter(Mandatory)][string]$Executable,
        [Parameter(Mandatory)][string[]]$Arguments,
        [string]$WorkingDirectory = $script:Repo,
        [switch]$AllowFailure
    )
    Write-Log ('RUN {0} {1}' -f (Split-Path -Leaf $Executable), ($Arguments -join ' '))
    $lines = [System.Collections.Generic.List[string]]::new()
    Push-Location -LiteralPath $WorkingDirectory
    try {
        $global:LASTEXITCODE = 0
        & $Executable @Arguments 2>&1 | ForEach-Object {
            $msg = [string]$_
            $lines.Add($msg)
            Write-Log $msg 'OUTPUT'
        }
        $code = $LASTEXITCODE
        if ($null -eq $code) { $code = 1 }
    } finally { Pop-Location }
    if ($code -ne 0 -and -not $AllowFailure) {
        throw "Command failed (exit $code): $Executable $($Arguments -join ' ')"
    }
    return [pscustomobject]@{ ExitCode = [int]$code; Lines = [string[]]$lines.ToArray() }
}
function Invoke-GitCommand {
    param([string]$At, [string[]]$Arguments, [switch]$AllowFailure)
    return Invoke-Native -Executable ((Get-Command git -CommandType Application -ErrorAction Stop).Source) -Arguments (@('-C', $At) + $Arguments) -WorkingDirectory $script:Repo -AllowFailure:$AllowFailure
}
function Get-GitOneLine {
    param([string]$At, [string[]]$Arguments)
    $r = Invoke-GitCommand -At $At -Arguments $Arguments
    if ($r.Lines.Count -ne 1) { throw "Expected a single-line Git result: $($Arguments -join ' ')" }
    return $r.Lines[0].Trim()
}
function Confirm-Action {
    param([string]$Text)
    if ($NonInteractive) { return }
    $reply = Read-Host "$Text (type YES)"
    if ($reply -cne 'YES') { throw 'Cancelled by user; existing data preserved.' }
}
function Assert-True {
    param([bool]$Condition, [string]$Description)
    if (-not $Condition) { throw "Verification failed: $Description" }
    Write-Log "PASS: $Description" 'CHECK'
}


function Invoke-FaultPoint {
    param([string]$Point)
    if ($FaultAt -eq $Point) { throw "Injected failure at $Point" }
}
function Assert-NoSensitiveStaging {
    # This is a conservative screening gate, not a substitute for human review.
    $paths = Invoke-GitCommand $script:Repo @('diff', '--cached', '--name-only')
    $blocked = @($paths.Lines | Where-Object {
        $_ -match '(?i)(^|/)(\.env(\..*)?|id_(rsa|ed25519)|credentials\.json|secrets?([./_-]|$))' -or
        $_ -match '(?i)\.(pem|key|p12|pfx)$'
    })
    if ($blocked.Count -gt 0) {
        throw "Sensitive-looking paths are staged; unstage and review before committing: $($blocked -join ', ')"
    }
}
function Publish-Pipeline {
    param([string]$ToolDirectory)
    $prefix = $script:Repo.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
    if (-not $ToolDirectory.StartsWith($prefix, [StringComparison]::Ordinal)) {
        throw '-PublishPipeline requires its .ps1 scripts to be inside Destiny.'
    }
    $relative = $ToolDirectory.Substring($prefix.Length).Replace('\', '/')
    if ($relative -eq 'carbon-grpc' -or $relative.StartsWith('carbon-grpc/') -or $relative -eq 'target' -or $relative.StartsWith('target/')) {
        throw 'Migration toolkit cannot be published from carbon-grpc or target.'
    }
    # Deliberately whitelist source artifacts: never accidentally add transcripts,
    # test logs, build outputs, private keys or zip archives kept beside the scripts.
    $manifest = @(
        'Import-CarbonGrpc.ps1', 'Test-CarbonGrpc.ps1', 'Import-CarbonGrpc.Tests.ps1',
        'InstallerContract.Tests.py', 'GitMechanics.Tests.py', 'README.md', 'AUDIT.md', '.gitignore'
    )
    foreach ($name in $manifest) {
        if (-not (Test-Path -LiteralPath (Join-Path $ToolDirectory $name) -PathType Leaf)) {
            throw "Missing required migration artifact: $name"
        }
    }
    $paths = @($manifest | ForEach-Object { "$relative/$_" })
    Save-State 'publish-toolkit-stage'
    [void](Invoke-GitCommand $script:Repo (@('add', '-A', '--') + $paths))
    $gitlinks = Invoke-GitCommand $script:Repo (@('ls-files', '--stage', '--') + $paths)
    Assert-True ((@($gitlinks.Lines | Where-Object { $_ -match '^160000\s' })).Count -eq 0) 'Toolkit contains no staged Git links'
    [void](Invoke-GitCommand $script:Repo (@('diff', '--cached', '--check', '--') + $paths))
    [void](Invoke-GitCommand $script:Repo (@('diff', '--cached', '--stat', '--') + $paths))
    Invoke-FaultPoint 'after-pipeline-stage'
    $dirty = Invoke-GitCommand $script:Repo (@('diff', '--cached', '--quiet', '--') + $paths) -AllowFailure
    if ($dirty.ExitCode -notin @(0,1)) { throw 'Unable to inspect pending toolkit changes.' }
    if ($dirty.ExitCode -eq 1) {
        Confirm-Action 'Commit ONLY the migration toolkit files shown above?'
        Save-State 'publish-toolkit-commit'
        # --only creates the commit from the specified working-tree paths,
        # leaving unrelated staged Destiny changes in the index.
        [void](Invoke-GitCommand $script:Repo (@('commit', '--only', '-m', $PipelineMessage, '--') + $paths))
        Invoke-FaultPoint 'after-pipeline-commit'
    } else { Write-Log 'Toolkit already matches the committed version.' }
    $toolTree = Invoke-GitCommand $script:Repo @('ls-tree', '-r', 'HEAD', '--', $relative)
    foreach ($name in $manifest) {
        $expectedEntry = "$relative/$name"
        Assert-True ((@($toolTree.Lines | Where-Object { ($_ -split "`t", 2)[-1] -eq $expectedEntry })).Count -gt 0) "Toolkit file committed: $name"
    }
    if ($Push) {
        Save-State 'publish-toolkit-push'
        Confirm-Action "Push $ExpectedBranch (including the toolkit commit) to origin?"
        Invoke-FaultPoint 'before-pipeline-push'
        [void](Invoke-GitCommand $script:Repo @('push', '--set-upstream', 'origin', $ExpectedBranch))
    }
    Save-State 'toolkit-published'
    Write-Log "PUBLISH_PIPELINE: Toolkit tracked at $relative on $ExpectedBranch; push requested: $Push"
}
function Restore-SourceIfSafe {
    # Roll back only the filesystem move, never reset existing Git commits.
    if (-not $script:SourceMoved -or -not $script:SourceBackup) { return }
    $original = Join-Path $script:Repo 'carbon-grpc'
    if (-not (Test-Path -LiteralPath $script:SourceBackup) -or
        (Test-Path -LiteralPath $original)) {
        Write-Log 'Source auto-restore not safe: backup missing or destination already exists.' 'WARN'
        return
    }
    $ongoingMerge = Invoke-GitCommand $script:Repo @('rev-parse', '-q', '--verify', 'MERGE_HEAD') -AllowFailure
    $committed = Invoke-GitCommand $script:Repo @('ls-tree', 'HEAD', '--', 'carbon-grpc')
    if ($ongoingMerge.ExitCode -eq 0 -or $committed.Lines.Count -ne 0) {
        Write-Log 'Source auto-restore skipped: Git is merging or HEAD includes target.' 'WARN'
        return
    }
    Move-Item -LiteralPath $script:SourceBackup -Destination $original -ErrorAction Stop
    $script:SourceMoved = $false
    Write-Log 'Original source directory automatically restored after pre-merge failure.' 'RECOVERY'
}

try {
    # Create logs before resolving the repository so even invalid inputs get a failure record.
    $root = [System.IO.Path]::GetFullPath($LogRoot)
    # Reject in-repository logs before creating any files there.
    if (Test-Path -LiteralPath $RepoPath -PathType Container) {
        $initialRepo = (Resolve-Path -LiteralPath $RepoPath).ProviderPath
        if ($root -eq $initialRepo -or $root.StartsWith(($initialRepo.TrimEnd('/') + '/'), [StringComparison]::Ordinal)) {
            throw 'LogRoot must be outside the Destiny repository.'
        }
    }
    $script:RunDir = Join-Path $root ('run-{0}-{1}' -f (Get-Date -Format 'yyyyMMdd-HHmmssfff'), ([guid]::NewGuid().ToString('N').Substring(0,8)))
    New-Item -ItemType Directory -Force -Path $script:RunDir | Out-Null
    $script:LogFile = Join-Path $script:RunDir 'pipeline.log'
    [System.IO.File]::WriteAllText($script:LogFile, '')
    try {
        Start-Transcript -Path (Join-Path $script:RunDir 'console-transcript.log') -ErrorAction Stop | Out-Null
        $script:TranscriptStarted = $true
    } catch { Write-Log 'Host does not support Start-Transcript; pipeline.log remains active.' 'WARN' }
    if ($Push -and -not ($Apply -or $PublishPipeline)) { throw '-Push requires -Apply or -PublishPipeline; preparation mode never pushes.' }
    if ($Apply -and $PublishPipeline) { throw '-Apply and -PublishPipeline must be separate invocations.' }
    if ($CommitPending -and $PublishPipeline) { throw '-CommitPending cannot be combined with -PublishPipeline.' }
    if ($FaultAt -and $env:DESTINY_JOSH_TEST_FAULTS -ne '1') { throw 'Fault injection is disabled outside the test harness.' }
    if ($CommitPending -and -not $Apply) { throw '-CommitPending requires -Apply.' }
    if ($TargetDirectory -ne 'carbon-grpc') { throw 'This hardened pipeline only supports the carbon-grpc directory.' }
    $script:Repo = (Resolve-Path -LiteralPath $RepoPath).ProviderPath
    # Repository-local tooling is supported so the pipeline remains version controlled.
    # All runtime logs and source backups must remain outside Destiny.
    $toolDirectory = [System.IO.Path]::GetFullPath($PSScriptRoot)
    $legacyToolkit = Join-Path $script:Repo 'destiny-josh-migration'
    if ($Apply -and -not $toolDirectory.Equals($legacyToolkit, [StringComparison]::Ordinal) -and
        (Test-Path -LiteralPath (Join-Path $legacyToolkit 'Import-CarbonGrpc.ps1') -PathType Leaf)) {
        throw 'A duplicate obsolete migration toolkit remains under destiny/destiny-josh-migration; move it outside the repository before -Apply.'
    }
    if ($script:RunDir.StartsWith(($script:Repo.TrimEnd('/') + '/'), [System.StringComparison]::Ordinal)) {
        throw 'LogRoot must be outside the Destiny repository.'
    }
    # The Git trace files persist even if the script exits abnormally.
    $env:GIT_TRACE2_EVENT = Join-Path $script:RunDir 'git-trace2.jsonl'
    $env:GIT_TRACE_PERFORMANCE = Join-Path $script:RunDir 'git-performance.log'
    $env:GIT_TRACE = Join-Path $script:RunDir 'git-trace.log'
    $env:GIT_TERMINAL_PROMPT = '0'
    Save-State 'preflight'

    $actualRoot = Get-GitOneLine $script:Repo @('rev-parse', '--show-toplevel')
    Assert-True ($actualRoot -eq $script:Repo) 'Destiny repository root matches -RepoPath'
    $branch = Get-GitOneLine $script:Repo @('branch', '--show-current')
    Assert-True ($branch -eq $ExpectedBranch) "On branch $ExpectedBranch"
    $mergeHeadPreflight = Invoke-GitCommand $script:Repo @('rev-parse', '-q', '--verify', 'MERGE_HEAD') -AllowFailure
    Assert-True ($mergeHeadPreflight.ExitCode -ne 0) 'No merge in progress'
    if ($PublishPipeline) {
        Publish-Pipeline -ToolDirectory $toolDirectory
        return
    }
    $oldHead = Get-GitOneLine $script:Repo @('rev-parse', 'HEAD')
    $source = Join-Path $script:Repo $TargetDirectory
    Assert-True (Test-Path -LiteralPath $source -PathType Container) 'carbon-grpc directory exists'
    Assert-True (Test-Path -LiteralPath (Join-Path $source '.git') -PathType Container) 'carbon-grpc has a private .git directory (not a linked worktree)'
    $sourceRoot = Get-GitOneLine $source @('rev-parse', '--show-toplevel')
    Assert-True ($sourceRoot -eq $source) 'carbon-grpc is its own Git repository'
    $sourceHead = Get-GitOneLine $source @('rev-parse', 'HEAD')
    $sourceState = Invoke-GitCommand $source @('status', '--porcelain=v1', '-uall')
    Assert-True ($sourceState.Lines.Count -eq 0) 'carbon-grpc has no uncommitted tracked or untracked changes'
    $mergeHead = Invoke-GitCommand $script:Repo @('rev-parse', '-q', '--verify', 'MERGE_HEAD') -AllowFailure
    Assert-True ($mergeHead.ExitCode -ne 0) 'No merge in progress'
    $gitmodules = Invoke-GitCommand $script:Repo @('ls-files', '--error-unmatch', '.gitmodules') -AllowFailure
    if ($gitmodules.ExitCode -eq 0) {
        $modulesConfig = Invoke-GitCommand $script:Repo @('config', '-f', (Join-Path $script:Repo '.gitmodules'), '--get-regexp', 'submodule\..*\.path') -AllowFailure
        if (($modulesConfig.Lines -join "`n") -match '(?m)\s+carbon-grpc\s*$') { throw 'A real carbon-grpc submodule is configured in .gitmodules; manual submodule deconfiguration required.' }
    }
    $committedMode = Invoke-GitCommand $script:Repo @('ls-tree', 'HEAD', '--', $TargetDirectory)
    Assert-True ($committedMode.Lines.Count -eq 0) 'Destination HEAD does not yet contain carbon-grpc'
    $indexMode = Invoke-GitCommand $script:Repo @('ls-files', '--stage', '--', $TargetDirectory)
    $nonGitLinks = @($indexMode.Lines | Where-Object { $_ -notmatch '^160000\s' })
    if ($nonGitLinks.Count -gt 0) {
        throw 'carbon-grpc is already tracked as ordinary files, or has mixed index entries.'
    }

    Invoke-FaultPoint 'after-preflight'
    Save-State 'backup'
    # Save the exact index bytes, including any provisional staged gitlink.
    # Never restore blindly: a successful checkpoint commit changes HEAD,
    # and concurrent editors may have changed the index in the meantime.
    $indexPath = Get-GitOneLine $script:Repo @('rev-parse', '--git-path', 'index')
    if (-not [IO.Path]::IsPathRooted($indexPath)) { $indexPath = Join-Path $script:Repo $indexPath }
    if (Test-Path -LiteralPath $indexPath -PathType Leaf) {
        $script:IndexBackup = Join-Path $script:RunDir 'destiny-index-before.bin'
        Copy-Item -LiteralPath $indexPath -Destination $script:IndexBackup -ErrorAction Stop
        Save-State 'backup-index-saved'
    }
    $backupDestiny = Join-Path $script:RunDir 'destiny-before.bundle'
    $backupSource = Join-Path $script:RunDir 'carbon-grpc-before.bundle'
    [void](Invoke-GitCommand $script:Repo @('bundle', 'create', $backupDestiny, '--all', 'HEAD'))
    [void](Invoke-GitCommand $source @('bundle', 'create', $backupSource, '--all', 'HEAD'))
    # Full index/diff inventory, plus checksum of the source HEAD tree.
    [void](Invoke-GitCommand $script:Repo @('status', '--porcelain=v1', '--untracked-files=normal'))
    [void](Invoke-GitCommand $script:Repo @('diff', '--cached', '--stat'))
    $sourceTree = Get-GitOneLine $source @('rev-parse', 'HEAD^{tree}')
    @("destiny-head=$oldHead", "carbon-grpc-head=$sourceHead", "carbon-grpc-tree=$sourceTree") |
        Set-Content -LiteralPath (Join-Path $script:RunDir 'revisions.txt')

    Invoke-FaultPoint 'after-backup'
    Save-State 'install-josh'
    if ($JoshFilterPath) {
        $joshBinary = (Resolve-Path -LiteralPath $JoshFilterPath).ProviderPath
    } else {
        $cmd = Get-Command josh-filter -CommandType Application -ErrorAction SilentlyContinue
        if ($cmd) { $joshBinary = $cmd.Source }
        else {
            $cargoBin = if ($env:CARGO_INSTALL_ROOT) { Join-Path $env:CARGO_INSTALL_ROOT 'bin/josh-filter' }
                        elseif ($env:CARGO_HOME) { Join-Path $env:CARGO_HOME 'bin/josh-filter' }
                        else { Join-Path $HOME '.cargo/bin/josh-filter' }
            if (Test-Path -LiteralPath $cargoBin -PathType Leaf) { $joshBinary = $cargoBin }
            elseif ($SkipInstall) { throw 'josh-filter was not found and -SkipInstall was set.' }
            else {
                [void](Invoke-Native -Executable 'cargo' -Arguments @('install', 'josh-cli', '--locked', '--git', 'https://github.com/josh-project/josh.git', '--tag', $JoshTag, '--bin', 'josh-filter') -WorkingDirectory $script:Repo)
                $joshBinary = $cargoBin
            }
        }
    }
    Assert-True (Test-Path -LiteralPath $joshBinary -PathType Leaf) "josh-filter installed: $joshBinary"
    # Configure the invocation explicitly; no global Josh remotes or proxies needed.
    $filter = ':prefix=carbon-grpc'
    $env:RUST_LOG = 'info'
    [void](Invoke-Native -Executable $joshBinary -Arguments @($filter, '-p') -WorkingDirectory $script:Repo)

    Invoke-FaultPoint 'after-install'
    Save-State 'prepare-import'
    $scratch = Join-Path $script:RunDir 'scratch-repository'
    [void](Invoke-GitCommand $script:Repo @('clone', '--local', '--no-hardlinks', '--no-checkout', '--', $script:Repo, $scratch))
    [void](Invoke-GitCommand $scratch @('checkout', '--detach', $oldHead))
    $author = Get-GitOneLine $script:Repo @('config', 'user.name')
    $email = Get-GitOneLine $script:Repo @('config', 'user.email')
    [void](Invoke-GitCommand $scratch @('config', 'user.name', $author))
    [void](Invoke-GitCommand $scratch @('config', 'user.email', $email))
    [void](Invoke-GitCommand $scratch @('fetch', '--no-tags', '--', $source, 'HEAD'))
    $ref = 'refs/josh/import-carbon-grpc'
    [void](Invoke-Native -Executable $joshBinary -Arguments @($filter, 'FETCH_HEAD', '--update', $ref) -WorkingDirectory $scratch)
    $filteredHead = Get-GitOneLine $scratch @('rev-parse', $ref)
    $filteredTree = Get-GitOneLine $scratch @('rev-parse', ('{0}:carbon-grpc' -f $filteredHead))
    Assert-True ($filteredTree -eq $sourceTree) 'Josh filtered tree equals the original source tree'
    $nestedLinks = Invoke-GitCommand $scratch @('ls-tree', '-r', $filteredHead)
    Assert-True ((@($nestedLinks.Lines | Where-Object { $_ -match '^160000\s' })).Count -eq 0) 'Filtered source contains no embedded Git links'
    [void](Invoke-GitCommand $scratch @('merge', '--allow-unrelated-histories', '--no-ff', '--no-edit', $ref))
    $importHead = Get-GitOneLine $scratch @('rev-parse', 'HEAD')
    $treeResult = Invoke-GitCommand $scratch @('ls-tree', 'HEAD', '--', $TargetDirectory)
    Assert-True (($treeResult.Lines -join '') -match '^040000 tree ') 'Imported path is a normal Git tree'
    $importedTree = Get-GitOneLine $scratch @('rev-parse', ('HEAD:{0}' -f $TargetDirectory))
    Assert-True ($importedTree -eq $sourceTree) 'Imported source matches original committed files'
    [void](Invoke-GitCommand $scratch @('fsck', '--connectivity-only', '--no-reflogs'))

    Invoke-FaultPoint 'after-import-merge'
    Save-State 'preserve-import'
    $script:MigrationRef = 'refs/heads/migration/josh-carbon-grpc-{0}' -f (Split-Path -Leaf $script:RunDir)
    [void](Invoke-GitCommand $script:Repo @('fetch', '--no-tags', '--', $scratch, "HEAD:$script:MigrationRef"))
    $savedHead = Get-GitOneLine $script:Repo @('rev-parse', $script:MigrationRef)
    Assert-True ($savedHead -eq $importHead) 'Recovery import branch points to verified merge commit'
    [void](Invoke-GitCommand $script:Repo @('bundle', 'create', (Join-Path $script:RunDir 'import-branch.bundle'), $script:MigrationRef))
    if (-not $Apply) {
        Save-State 'prepared'
        Invoke-FaultPoint 'after-prepare'
        Write-Log "PREPARED: import branch $script:MigrationRef. Main branch and index untouched. Run with -Apply -CommitPending when ready."
    } else {
        Save-State 'review-before-apply'
        $headStill = Get-GitOneLine $script:Repo @('rev-parse', 'HEAD')
        Assert-True ($headStill -eq $oldHead) 'Original HEAD unchanged since preflight'
        $branchStill = Get-GitOneLine $script:Repo @('branch', '--show-current')
        Assert-True ($branchStill -eq $ExpectedBranch) 'Original branch still checked out'
        if (-not $CommitPending) {
            $changes = Invoke-GitCommand $script:Repo @('status', '--porcelain=v1', '-uno')
            $nonSourceChanges = @($changes.Lines | Where-Object { $_ -notmatch '^.. carbon-grpc(/|$)' })
            if ($nonSourceChanges.Count -gt 0) { throw 'Destiny contains tracked/staged changes; use -CommitPending to checkpoint them before applying.' }
        }
        Invoke-FaultPoint 'before-checkpoint'
        Confirm-Action 'Apply verified import to distributed-dev?'
        # Unstage a provisional gitlink in all apply modes; it must never be
        # committed, even when there are no other pending changes.
        $trackedLink = Invoke-GitCommand $script:Repo @('ls-files', '--stage', '--', $TargetDirectory)
        if ($trackedLink.Lines.Count -gt 0) {
            [void](Invoke-GitCommand $script:Repo @('restore', '--staged', '--', $TargetDirectory))
        }
        if ($CommitPending) {
            Save-State 'checkpoint-pending'
            # Stage user changes but never add nested repo or build output.
            [void](Invoke-GitCommand $script:Repo @('add', '-A', '--', '.', ':(exclude)carbon-grpc', ':(exclude)target'))
            $unexpectedLinks = Invoke-GitCommand $script:Repo @('ls-files', '--stage')
            $embedded = @($unexpectedLinks.Lines | Where-Object { $_ -match '^160000\s' })
            Assert-True ($embedded.Count -eq 0) 'No staged Git links anywhere in Destiny'
            $badTarget = Invoke-GitCommand $script:Repo @('diff', '--cached', '--name-only', '--', 'target')
            Assert-True ($badTarget.Lines.Count -eq 0) 'No build output under target/ staged'
            [void](Invoke-GitCommand $script:Repo @('diff', '--cached', '--check'))
            Assert-NoSensitiveStaging
            $staged = Invoke-GitCommand $script:Repo @('diff', '--cached', '--stat')
            if ($staged.Lines.Count -gt 0) {
                Confirm-Action 'Commit the staged Destiny changes shown above?'
                [void](Invoke-GitCommand $script:Repo @('commit', '-m', $PendingMessage))
                Invoke-FaultPoint 'after-checkpoint'
            }
        }
        # Protect against concurrent Codex/editor changes in the nested repository.
        $latestSourceHead = Get-GitOneLine $source @('rev-parse', 'HEAD')
        Assert-True ($latestSourceHead -eq $sourceHead) 'carbon-grpc HEAD unchanged during preparation'
        $latestSourceChanges = Invoke-GitCommand $source @('status', '--porcelain=v1', '-uall')
        Assert-True ($latestSourceChanges.Lines.Count -eq 0) 'carbon-grpc still clean immediately before source move'
        $pendingTracked = Invoke-GitCommand $script:Repo @('status', '--porcelain=v1', '-uno')
        Assert-True ($pendingTracked.Lines.Count -eq 0) 'Tracked files and index are clean before merge'
        # Untracked files outside carbon-grpc and target/ may block a checkout.
        $otherUntracked = Invoke-GitCommand $script:Repo @('ls-files', '--others', '--exclude-standard')
        $untrackedBlockers = @($otherUntracked.Lines | Where-Object { $_ -notmatch '^(carbon-grpc/|target/)' })
        Assert-True ($untrackedBlockers.Count -eq 0) 'No unrelated untracked files could block merge'
        Save-State 'backup-working-source'
        $backupDir = Join-Path $script:RunDir 'source-directory-backup'
        New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
        $script:SourceBackup = Join-Path $backupDir 'carbon-grpc'
        Move-Item -LiteralPath $source -Destination $script:SourceBackup -ErrorAction Stop
        $script:SourceMoved = $true
        Save-State 'source-moved'
        Invoke-FaultPoint 'after-source-move'
        Assert-True (Test-Path -LiteralPath (Join-Path $script:SourceBackup '.git')) 'Original nested Git metadata retained in backup'
        Save-State 'merge-into-distributed-dev'
        Invoke-FaultPoint 'before-merge'
        # Both histories share oldHead; a merge integrates the checkpoint if any.
        [void](Invoke-GitCommand $script:Repo @('merge', '--no-ff', '--no-edit', $script:MigrationRef))
        Save-State 'verify-merged-result'
        Invoke-FaultPoint 'after-merge'
        $merged = Invoke-GitCommand $script:Repo @('ls-files', '--stage', '--', $TargetDirectory)
        Assert-True ($merged.Lines.Count -gt 0) 'carbon-grpc source files are tracked'
        Assert-True ((@($merged.Lines | Where-Object { $_ -match '^160000\s' })).Count -eq 0) 'No carbon-grpc gitlink remains'
        Assert-True (-not (Test-Path -LiteralPath (Join-Path $source '.git'))) 'carbon-grpc is no longer a nested repository'
        $mergedTree = Get-GitOneLine $script:Repo @('rev-parse', ('HEAD:{0}' -f $TargetDirectory))
        Assert-True ($mergedTree -eq $sourceTree) 'Merged source tree exactly equals original source HEAD'
        [void](Invoke-GitCommand $script:Repo @('merge-base', '--is-ancestor', $filteredHead, 'HEAD'))
        [void](Invoke-GitCommand $script:Repo @('fsck', '--connectivity-only', '--no-reflogs'))
        [void](Invoke-GitCommand $script:Repo @('diff', '--check', 'HEAD'))
        if ($Push) {
            Save-State 'push'
            Confirm-Action 'Push distributed-dev to origin without force?'
            Invoke-FaultPoint 'before-push'
            [void](Invoke-GitCommand $script:Repo @('push', '--set-upstream', 'origin', $ExpectedBranch))
        }
        Save-State 'completed'
        Write-Log "COMPLETED: $ExpectedBranch includes carbon-grpc files and Josh-rewritten history. Backup: $script:SourceBackup"
    }
} catch {
    $problem = $_.Exception.Message
    $script:FailureAt = $script:Stage
    if ($script:RunDir -and (Test-Path -LiteralPath $script:RunDir)) {
        try { Save-State 'failed'; Write-Log $problem 'ERROR' } catch { Write-Host "ERROR: $problem" }
    } else { Write-Host "ERROR: $problem" }
    if ($script:SourceMoved) {
        try { Restore-SourceIfSafe; Save-State 'failed' } catch { Write-Host "Source auto-restore failed: $($_.Exception.Message)" }
    }
    if ($script:SourceMoved) {
        Write-Host "SOURCE BACKUP PRESERVED: $script:SourceBackup"
        Write-Host 'If a merge is in progress, inspect git status and consider git merge --abort before restoring the backup. No automatic reset is performed.'
    }
    throw
} finally {
    if ($script:RunDir) { Write-Host "Migration logs: $script:RunDir" }
    if ($script:TranscriptStarted) { Stop-Transcript | Out-Null }
    $env:GIT_TRACE = $script:OldGitTrace
    $env:GIT_TRACE2_EVENT = $script:OldGitTrace2
    $env:GIT_TRACE_PERFORMANCE = $script:OldGitPerformance
    $env:GIT_TERMINAL_PROMPT = $script:OldGitPrompt
    $env:RUST_LOG = $script:OldRustLog
}
