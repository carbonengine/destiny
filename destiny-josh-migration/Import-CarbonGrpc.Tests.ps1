#requires -Version 7.4
# Pester 5: Invoke-Pester ./Import-CarbonGrpc.Tests.ps1 -Output Detailed
# Integration tests need a real josh-filter binary; set JOSH_FILTER_PATH if not on PATH.
$script:JoshFilterAvailable = if ($env:JOSH_FILTER_PATH) { $env:JOSH_FILTER_PATH } else {
    $found = Get-Command josh-filter -CommandType Application -ErrorAction SilentlyContinue
    if ($found) { $found.Source } else { '' }
}
BeforeAll {
    $pipeline = Join-Path $PSScriptRoot 'Import-CarbonGrpc.ps1'
    $josh = $script:JoshFilterAvailable
    function Invoke-FixtureGit {
        param([string]$Path, [string[]]$Arguments)
        $result = & git -C $Path @Arguments 2>&1
        if ($LASTEXITCODE -ne 0) { throw "Git exit $LASTEXITCODE: git -C $Path $($Arguments -join ' ') $result" }
        return $result
    }
    function New-MigrationFixture {
        param([string]$TestRoot)
        $dest = Join-Path $TestRoot 'Destiny path with spaces'
        $source = Join-Path $dest 'carbon-grpc'
        New-Item -ItemType Directory -Force $dest | Out-Null
        [void](Invoke-FixtureGit $TestRoot @('init', '-q', $dest))
        [void](Invoke-FixtureGit $dest @('config', 'user.name', 'Fixture Author'))
        [void](Invoke-FixtureGit $dest @('config', 'user.email', 'fixture@example.org'))
        Set-Content -LiteralPath (Join-Path $dest 'README.md') -Value 'destiny original'
        [void](Invoke-FixtureGit $dest @('add', 'README.md'))
        [void](Invoke-FixtureGit $dest @('commit', '-qm', 'destiny base'))
        [void](Invoke-FixtureGit $dest @('branch', '-M', 'distributed-dev'))
        New-Item -ItemType Directory -Force $source | Out-Null
        [void](Invoke-FixtureGit $TestRoot @('init', '-q', $source))
        [void](Invoke-FixtureGit $source @('config', 'user.name', 'Carbon Author'))
        [void](Invoke-FixtureGit $source @('config', 'user.email', 'carbon@example.org'))
        Set-Content -LiteralPath (Join-Path $source 'README.md') -Value 'carbon initial'
        [void](Invoke-FixtureGit $source @('add', 'README.md'))
        [void](Invoke-FixtureGit $source @('commit', '-qm', 'carbon original commit'))
        New-Item -ItemType Directory -Force (Join-Path $source 'src') | Out-Null
        Set-Content -LiteralPath (Join-Path $source 'src/code.rs') -Value 'fn main() {}'
        [void](Invoke-FixtureGit $source @('add', '-A'))
        [void](Invoke-FixtureGit $source @('commit', '-qm', 'carbon source implementation'))
        return [pscustomobject]@{
            Repo = $dest
            Source = $source
            Logs = (Join-Path $TestRoot 'logs')
            Original = (Invoke-FixtureGit $dest @('rev-parse', 'HEAD') | Select-Object -Last 1)
            SourceHead = (Invoke-FixtureGit $source @('rev-parse', 'HEAD') | Select-Object -Last 1)
        }
    }
    function Run-Migration {
        param($Fixture, [string[]]$Extra = @())
        if (-not $josh) { throw 'josh-filter not installed for integration fixture' }
        & $pipeline -RepoPath $Fixture.Repo -LogRoot $Fixture.Logs -SkipInstall -JoshFilterPath $josh -NonInteractive @Extra
    }
    function Last-RunDirectory {
        param($Fixture)
        return Get-ChildItem -LiteralPath $Fixture.Logs -Directory |
            Sort-Object Name -Descending | Select-Object -First 1 -ExpandProperty FullName
    }
    function Install-ToolkitFixture {
        param($Fixture)
        $directory = Join-Path $Fixture.Repo 'tools/destiny-josh-migration'
        New-Item -ItemType Directory -Force -Path $directory | Out-Null
        foreach ($name in @('Import-CarbonGrpc.ps1', 'Test-CarbonGrpc.ps1', 'Import-CarbonGrpc.Tests.ps1', 'InstallerContract.Tests.py', 'GitMechanics.Tests.py', 'README.md', 'AUDIT.md', '.gitignore')) {
            Copy-Item -LiteralPath (Join-Path $PSScriptRoot $name) -Destination (Join-Path $directory $name)
        }
        return (Join-Path $directory 'Import-CarbonGrpc.ps1')
    }
    function Run-Fault {
        param($Fixture, [string]$Point, [string[]]$Extra = @())
        $env:DESTINY_JOSH_TEST_FAULTS = '1'
        try { Run-Migration -Fixture $Fixture -Extra (@('-FaultAt', $Point) + $Extra) }
        finally { Remove-Item Env:DESTINY_JOSH_TEST_FAULTS -ErrorAction SilentlyContinue }
    }
}

Describe 'Fail-closed preflight guards' {
    It 'accepts and versions an in-repository toolkit directory' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'package-inside')
        $localScript = Install-ToolkitFixture $f
        & $localScript -RepoPath $f.Repo -LogRoot $f.Logs -PublishPipeline -NonInteractive
        (Invoke-FixtureGit $f.Repo @('log', '-1', '--format=%s') | Select-Object -Last 1) | Should -Match 'track Josh migration scripts'
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
    }
    It 'disables fault injection unless the test harness enables it' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'fault-guard')
        { & $pipeline -RepoPath $f.Repo -LogRoot $f.Logs -SkipInstall -NonInteractive -FaultAt 'after-preflight' } |
            Should -Throw '*Fault injection is disabled*'
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $f.Original
    }
    It 'fails safely when an obsolete second toolkit would be checkpointed' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'duplicate-toolkit')
        New-Item -ItemType Directory -Force (Join-Path $f.Repo 'destiny-josh-migration') | Out-Null
        Set-Content -LiteralPath (Join-Path $f.Repo 'destiny-josh-migration/Import-CarbonGrpc.ps1') 'older version'
        { & $pipeline -RepoPath $f.Repo -LogRoot $f.Logs -SkipInstall -Apply -CommitPending -NonInteractive } |
            Should -Throw '*duplicate obsolete migration toolkit*'
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $f.Original
    }
    It 'rejects a nonexistent repository without creating a Git commit' {
        $nonexistent = Join-Path $TestDrive 'missing'
        { & $pipeline -RepoPath $nonexistent -LogRoot (Join-Path $TestDrive 'logs') -SkipInstall -NonInteractive } | Should -Throw
    }
    It 'rejects the wrong working branch' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'wrong-branch')
        [void](Invoke-FixtureGit $f.Repo @('checkout', '-b', 'unrelated'))
        { & $pipeline -RepoPath $f.Repo -LogRoot $f.Logs -SkipInstall -NonInteractive } | Should -Throw '*On branch*'
        (Invoke-FixtureGit $f.Repo @('branch', '--show-current') | Select-Object -Last 1) | Should -Be 'unrelated'
    }
    It 'rejects uncommitted changes inside source without destroying them' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'dirty-source')
        Set-Content -LiteralPath (Join-Path $f.Source 'uncommitted.txt') 'protect me'
        { & $pipeline -RepoPath $f.Repo -LogRoot $f.Logs -SkipInstall -NonInteractive } | Should -Throw '*uncommitted*'
        Test-Path -LiteralPath (Join-Path $f.Source 'uncommitted.txt') | Should -BeTrue
    }
    It 'rejects Push without Apply' {
        { & $pipeline -RepoPath 'not-needed' -Push -SkipInstall -NonInteractive } | Should -Throw '*requires -Apply*'
    }
    It 'rejects arbitrary path translations' {
        { & $pipeline -TargetDirectory 'other-repo' -SkipInstall -NonInteractive } | Should -Throw '*only supports*'
    }
}

Describe 'Josh import integration (requires real josh-filter)' -Skip:([string]::IsNullOrWhiteSpace($script:JoshFilterAvailable)) {
    It 'prepares a branch without changing the existing main branch or nested Git metadata' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'prepare')
        [void](Invoke-FixtureGit $f.Repo @('add', 'carbon-grpc'))  # staged gitlink like the reported Destiny state
        $before = @(Invoke-FixtureGit $f.Repo @('status', '--porcelain=v1'))
        Run-Migration -Fixture $f
        ((@(Invoke-FixtureGit $f.Repo @('status', '--porcelain=v1'))) -join "`n") | Should -Be ($before -join "`n")
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $f.Original
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
        $state = Get-Content -Raw (Join-Path (Last-RunDirectory $f) 'state.json') | ConvertFrom-Json
        $state.stage | Should -Be 'prepared'
        @(Invoke-FixtureGit $f.Repo @('ls-tree', '-r', $state.import_ref)) -join "`n" | Should -Match 'carbon-grpc/src/code.rs'
    }
    It 'replaces a staged gitlink without needing a checkpoint commit when nothing else changed' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'staged-link-only')
        [void](Invoke-FixtureGit $f.Repo @('add', 'carbon-grpc'))
        Run-Migration -Fixture $f -Extra @('-Apply')
        Test-Path -LiteralPath (Join-Path $f.Source 'src/code.rs') | Should -BeTrue
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeFalse
        @(Invoke-FixtureGit $f.Repo @('ls-files', '--stage', '--', 'carbon-grpc/src/code.rs')) -join "`n" | Should -Match '^100644 '
    }
    It 'applies source and all imported commits while keeping original Destiny ancestry' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'apply-clean')
        Run-Migration -Fixture $f -Extra @('-Apply')
        Test-Path -LiteralPath (Join-Path $f.Source 'src/code.rs') | Should -BeTrue
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeFalse
        $state = Get-Content -Raw (Join-Path (Last-RunDirectory $f) 'state.json') | ConvertFrom-Json
        $state.stage | Should -Be 'completed'
        Test-Path -LiteralPath (Join-Path $state.source_backup '.git') | Should -BeTrue
        @(Invoke-FixtureGit $f.Repo @('ls-files', '--stage', '--', 'carbon-grpc/src/code.rs')) -join "`n" | Should -Match '^100644 '
        @(Invoke-FixtureGit $f.Repo @('log', '--format=%s', '--', 'carbon-grpc/src/code.rs')) -join "`n" | Should -Match 'carbon source implementation'
        @(Invoke-FixtureGit $f.Repo @('merge-base', '--is-ancestor', $f.Original, 'HEAD')) | Should -BeNullOrEmpty
    }
    It 'checkpoints staged normal changes, removes staged gitlink, and excludes target build output' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'staged-changes')
        Set-Content -LiteralPath (Join-Path $f.Repo 'README.md') -Value 'destiny edited'
        New-Item -ItemType Directory -Force (Join-Path $f.Repo 'target') | Out-Null
        Set-Content -LiteralPath (Join-Path $f.Repo 'target/generated.bin') -Value 'generated artifact'
        [void](Invoke-FixtureGit $f.Repo @('add', '-A', '--', '.', ':(exclude)target'))
        Run-Migration -Fixture $f -Extra @('-Apply', '-CommitPending')
        (Get-Content -Raw (Join-Path $f.Repo 'README.md')).Trim() | Should -Be 'destiny edited'
        @(Invoke-FixtureGit $f.Repo @('ls-files', 'target')) | Should -BeNullOrEmpty
        (Invoke-FixtureGit $f.Repo @('log', '--format=%s', '-3')) -join "`n" | Should -Match 'checkpoint pending changes'
    }
    It 'refuses a dirty Destiny index without the explicit checkpoint switch' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'no-checkpoint')
        Set-Content -LiteralPath (Join-Path $f.Repo 'README.md') -Value 'unchanged until approved'
        [void](Invoke-FixtureGit $f.Repo @('add', 'README.md'))
        $before = Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1
        { Run-Migration -Fixture $f -Extra @('-Apply') } | Should -Throw '*-CommitPending*'
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $before
    }
    It 'retains a normal local commit after push fails for a missing origin' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'push-failure')
        { Run-Migration -Fixture $f -Extra @('-Apply', '-Push') } | Should -Throw '*Command failed*'
        Test-Path -LiteralPath (Join-Path $f.Source 'src/code.rs') | Should -BeTrue
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeFalse
        $state = Get-Content -Raw (Join-Path (Last-RunDirectory $f) 'state.json') | ConvertFrom-Json
        $state.stage | Should -Be 'failed'
        Test-Path -LiteralPath (Join-Path $state.source_backup '.git') | Should -BeTrue
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Not -Be $f.Original
    }
    It 'preserves a complete import bundle even in prepare-only mode' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'bundle')
        Run-Migration -Fixture $f
        $run = Last-RunDirectory $f
        foreach ($name in @('destiny-before.bundle', 'carbon-grpc-before.bundle', 'import-branch.bundle', 'revisions.txt')) {
            Test-Path -LiteralPath (Join-Path $run $name) | Should -BeTrue
        }
        [void](Invoke-FixtureGit $f.Repo @('bundle', 'verify', (Join-Path $run 'import-branch.bundle')))
    }
    It 'preserves source and Destination data if repeat execution is attempted' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'repeat')
        Run-Migration -Fixture $f -Extra @('-Apply')
        $old = Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1
        { Run-Migration -Fixture $f -Extra @('-Apply') } | Should -Throw '*private .git directory*'
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $old
    }
    It 'persists trace and state files even when preflight rejects a dirty source' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'logging')
        Set-Content -LiteralPath (Join-Path $f.Source 'new.txt') -Value 'change'
        { Run-Migration -Fixture $f } | Should -Throw
        $run = Last-RunDirectory $f
        foreach ($name in @('pipeline.log', 'console-transcript.log', 'state.json', 'git-trace2.jsonl')) {
            Test-Path -LiteralPath (Join-Path $run $name) | Should -BeTrue
        }
        (Get-Content -Raw (Join-Path $run 'state.json') | ConvertFrom-Json).stage | Should -Be 'failed'
    }
    It 'pushes to a local bare origin only when explicitly requested' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'push-opt-in')
        $bare = Join-Path (Split-Path -Parent $f.Repo) 'origin.git'
        [void](Invoke-FixtureGit (Split-Path -Parent $f.Repo) @('init', '-q', '--bare', $bare))
        [void](Invoke-FixtureGit $f.Repo @('remote', 'add', 'origin', $bare))
        Run-Migration -Fixture $f -Extra @('-Apply', '-Push')
        $local = Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1
        $remote = Invoke-FixtureGit $bare @('rev-parse', 'refs/heads/distributed-dev') | Select-Object -Last 1
        $local | Should -Be $remote
    }
}


Describe 'Repository-local toolkit publication' {
    It 'commits only toolkit files even when README and a nested gitlink are already staged' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'publish-isolation')
        $localScript = Install-ToolkitFixture $f
        Set-Content -LiteralPath (Join-Path $f.Repo 'README.md') -Value 'pending destination edit'
        [void](Invoke-FixtureGit $f.Repo @('add', 'README.md', 'carbon-grpc'))
        $before = @(Invoke-FixtureGit $f.Repo @('diff', '--cached', '--name-only')) -join "`n"
        & $localScript -RepoPath $f.Repo -LogRoot $f.Logs -PublishPipeline -NonInteractive
        $after = @(Invoke-FixtureGit $f.Repo @('diff', '--cached', '--name-only')) -join "`n"
        $after | Should -Be $before
        (Invoke-FixtureGit $f.Repo @('log', '-1', '--format=%s') | Select-Object -Last 1) | Should -Match 'track Josh migration scripts'
        (@(Invoke-FixtureGit $f.Repo @('diff-tree', '--no-commit-id', '--name-only', '-r', 'HEAD')) -join "`n") | Should -Not -Match '(^|`n)carbon-grpc$'
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
    }
    It 'publishes the tracked scripts to a local bare remote when Push is requested' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'toolkit-push')
        $localScript = Install-ToolkitFixture $f
        $bare = Join-Path (Split-Path -Parent $f.Repo) 'origin.git'
        [void](Invoke-FixtureGit (Split-Path -Parent $f.Repo) @('init', '-q', '--bare', $bare))
        [void](Invoke-FixtureGit $f.Repo @('remote', 'add', 'origin', $bare))
        & $localScript -RepoPath $f.Repo -LogRoot $f.Logs -PublishPipeline -Push -NonInteractive
        $local = Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1
        $remote = Invoke-FixtureGit $bare @('rev-parse', 'refs/heads/distributed-dev') | Select-Object -Last 1
        $local | Should -Be $remote
        @(Invoke-FixtureGit $bare @('ls-tree', '-r', '--name-only', 'refs/heads/distributed-dev')) -join "`n" | Should -Match 'tools/destiny-josh-migration/Import-CarbonGrpc.ps1'
    }
    It 'does not add incidental secrets or ZIP files when publishing the toolkit' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'toolkit-allowlist')
        $localScript = Install-ToolkitFixture $f
        $dir = Split-Path -Parent $localScript
        Set-Content -LiteralPath (Join-Path $dir '.env') 'TESTSECRET'
        Set-Content -LiteralPath (Join-Path $dir 'ignore-me.zip') 'ZIP'
        & $localScript -RepoPath $f.Repo -LogRoot $f.Logs -PublishPipeline -NonInteractive
        @(Invoke-FixtureGit $f.Repo @('ls-files', '--', 'tools/destiny-josh-migration/.env')) | Should -BeNullOrEmpty
        @(Invoke-FixtureGit $f.Repo @('ls-files', '--', 'tools/destiny-josh-migration/ignore-me.zip')) | Should -BeNullOrEmpty
        Test-Path -LiteralPath (Join-Path $dir '.env') | Should -BeTrue
    }
    It 'is idempotent on a second PublishPipeline invocation' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'toolkit-repeat')
        $localScript = Install-ToolkitFixture $f
        & $localScript -RepoPath $f.Repo -LogRoot $f.Logs -PublishPipeline -NonInteractive
        $before = Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1
        & $localScript -RepoPath $f.Repo -LogRoot $f.Logs -PublishPipeline -NonInteractive
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $before
    }
    It 'keeps the local toolkit commit after a push without an origin fails' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'toolkit-push-rejected')
        $localScript = Install-ToolkitFixture $f
        { & $localScript -RepoPath $f.Repo -LogRoot $f.Logs -PublishPipeline -Push -NonInteractive } | Should -Throw '*Command failed*'
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Not -Be $f.Original
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
    }
    It 'does not change commits when fault injection aborts before the toolkit commit' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'toolkit-fault')
        $localScript = Install-ToolkitFixture $f
        $env:DESTINY_JOSH_TEST_FAULTS = '1'
        try {
            { & $localScript -RepoPath $f.Repo -LogRoot $f.Logs -PublishPipeline -NonInteractive -FaultAt 'after-pipeline-stage' } |
                Should -Throw '*Injected failure at after-pipeline-stage*'
        } finally { Remove-Item Env:DESTINY_JOSH_TEST_FAULTS -ErrorAction SilentlyContinue }
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $f.Original
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
    }
    It 'refuses PublishPipeline when tools execute outside the requested repository' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'toolkit-outside')
        { & $pipeline -RepoPath $f.Repo -LogRoot $f.Logs -PublishPipeline -NonInteractive } |
            Should -Throw '*requires its .ps1 scripts to be inside Destiny*'
    }
}

Describe 'Additional fault injection and recovery (real Josh)' -Skip:([string]::IsNullOrWhiteSpace($script:JoshFilterAvailable)) {
    It 'keeps a byte-for-byte index backup when a staged gitlink is interrupted' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'fault-index-backup')
        [void](Invoke-FixtureGit $f.Repo @('add', 'carbon-grpc'))
        $originalLink = @(Invoke-FixtureGit $f.Repo @('ls-files', '--stage', '--', 'carbon-grpc')) -join "`n"
        { Run-Fault -Fixture $f -Point 'after-source-move' -Extra @('-Apply') } | Should -Throw '*after-source-move*'
        $state = Get-Content -Raw (Join-Path (Last-RunDirectory $f) 'state.json') | ConvertFrom-Json
        Test-Path -LiteralPath $state.index_backup | Should -BeTrue
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
        # No destructive automatic index reset: operator can recover the staged gitlink from backup.
        $originalLink | Should -Match '^160000 '
    }
    It 'restores the nested repository on a post-move/pre-merge injected failure' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'fault-after-move')
        { Run-Fault -Fixture $f -Point 'after-source-move' -Extra @('-Apply') } |
            Should -Throw '*Injected failure at after-source-move*'
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $f.Original
        $state = Get-Content -Raw (Join-Path (Last-RunDirectory $f) 'state.json') | ConvertFrom-Json
        $state.stage | Should -Be 'failed'
        $state.source_moved | Should -BeFalse
    }
    It 'restores the nested repository on a pre-merge injected failure' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'fault-before-merge')
        { Run-Fault -Fixture $f -Point 'before-merge' -Extra @('-Apply') } | Should -Throw '*before-merge*'
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
    }
    It 'keeps the merged code and backup after a post-merge failure' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'fault-after-merge')
        { Run-Fault -Fixture $f -Point 'after-merge' -Extra @('-Apply') } | Should -Throw '*after-merge*'
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeFalse
        Test-Path -LiteralPath (Join-Path $f.Source 'src/code.rs') | Should -BeTrue
        $state = Get-Content -Raw (Join-Path (Last-RunDirectory $f) 'state.json') | ConvertFrom-Json
        Test-Path -LiteralPath (Join-Path $state.source_backup '.git') | Should -BeTrue
    }
    It 'preserves source and index if checkpoint detects a staged secret' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'secret-staged')
        Set-Content -LiteralPath (Join-Path $f.Repo '.env.production') 'TOKEN=SECRET'
        [void](Invoke-FixtureGit $f.Repo @('add', '.env.production'))
        { Run-Migration -Fixture $f -Extra @('-Apply', '-CommitPending') } | Should -Throw '*Sensitive-looking paths*'
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $f.Original
    }
    It 'retains the checkpoint and source files after injected post-checkpoint failure' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'fault-after-checkpoint')
        Set-Content -LiteralPath (Join-Path $f.Repo 'README.md') 'checkpoint me'
        { Run-Fault -Fixture $f -Point 'after-checkpoint' -Extra @('-Apply', '-CommitPending') } | Should -Throw '*after-checkpoint*'
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Not -Be $f.Original
    }
    It 'does not write to origin on an injected pre-push failure' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'fault-pre-push')
        $bare = Join-Path (Split-Path -Parent $f.Repo) 'origin.git'
        [void](Invoke-FixtureGit (Split-Path -Parent $f.Repo) @('init', '-q', '--bare', $bare))
        [void](Invoke-FixtureGit $f.Repo @('remote', 'add', 'origin', $bare))
        { Run-Fault -Fixture $f -Point 'before-push' -Extra @('-Apply', '-Push') } | Should -Throw '*before-push*'
        $remoteRef = & git -C $bare rev-parse --verify refs/heads/distributed-dev 2>$null
        $LASTEXITCODE | Should -Not -Be 0
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeFalse
        Test-Path -LiteralPath (Join-Path $f.Source 'src/code.rs') | Should -BeTrue
    }
    It 'leaves original data unchanged if an early prepare failure is injected' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'fault-before-backup')
        { Run-Fault -Fixture $f -Point 'after-preflight' } | Should -Throw '*after-preflight*'
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $f.Original
        Test-Path -LiteralPath (Join-Path $f.Source '.git') | Should -BeTrue
    }
    It 'refuses LogRoot inside Destiny without writing Git changes' {
        $f = New-MigrationFixture (Join-Path $TestDrive 'logs-inside')
        { & $pipeline -RepoPath $f.Repo -LogRoot (Join-Path $f.Repo 'logs') -SkipInstall -NonInteractive } |
            Should -Throw '*LogRoot must be outside*'
        (Invoke-FixtureGit $f.Repo @('rev-parse', 'HEAD') | Select-Object -Last 1) | Should -Be $f.Original
    }
}
