#requires -Version 7.4
<#
.SYNOPSIS
  Runs the Josh import fixture suite with verbose logs and NUnit XML results.
.EXAMPLE
  ./Test-CarbonGrpc.ps1 -Bootstrap
#>
[CmdletBinding()]
param(
    [switch]$Bootstrap,
    [switch]$SkipPython,
    [string]$JoshTag = 'r26.08.28',
    [string]$LogRoot = (Join-Path $HOME '.local/state/destiny-josh-migrations/tests')
)
$ErrorActionPreference = 'Stop'
$root = Join-Path ([System.IO.Path]::GetFullPath($LogRoot)) ('test-{0}-{1}' -f (Get-Date -Format 'yyyyMMdd-HHmmssfff'), ([guid]::NewGuid().ToString('N').Substring(0,8)))
New-Item -ItemType Directory -Force -Path $root | Out-Null
$transcriptStarted = $false
try {
    try {
        Start-Transcript -Path (Join-Path $root 'pester-console.log') -ErrorAction Stop | Out-Null
        $transcriptStarted = $true
    } catch { Write-Warning 'Start-Transcript unavailable; test results and command logs remain enabled.' }
    Write-Host "Test results/logs: $root"
    if (-not (Get-Module -ListAvailable -Name Pester | Where-Object { $_.Version.Major -ge 5 })) {
        if (-not $Bootstrap) { throw 'Pester 5 is required. Run this test runner with -Bootstrap to install missing prerequisites.' }
        if (Get-Command Install-PSResource -ErrorAction SilentlyContinue) {
            Install-PSResource -Name Pester -Scope CurrentUser -TrustRepository -Quiet
        } elseif (Get-Command Install-Module -ErrorAction SilentlyContinue) {
            Install-Module -Name Pester -MinimumVersion 5.0 -Scope CurrentUser -Force -AllowClobber
        } else { throw 'No PowerShell module installer found; install Pester 5 manually.' }
    }
    Import-Module Pester -MinimumVersion 5.0 -ErrorAction Stop

    if (-not $env:JOSH_FILTER_PATH) {
        $tool = Get-Command josh-filter -CommandType Application -ErrorAction SilentlyContinue
        if (-not $tool) {
            $candidate = if ($env:CARGO_INSTALL_ROOT) { Join-Path $env:CARGO_INSTALL_ROOT 'bin/josh-filter' }
                         elseif ($env:CARGO_HOME) { Join-Path $env:CARGO_HOME 'bin/josh-filter' }
                         else { Join-Path $HOME '.cargo/bin/josh-filter' }
            if (-not (Test-Path -LiteralPath $candidate) -and $Bootstrap) {
                & cargo install josh-cli --locked --git https://github.com/josh-project/josh.git --tag $JoshTag --bin josh-filter
                if ($LASTEXITCODE -ne 0) { throw 'Failed to install josh-filter binary from josh-cli package.' }
            }
            if (Test-Path -LiteralPath $candidate) { $env:JOSH_FILTER_PATH = $candidate }
        } else { $env:JOSH_FILTER_PATH = $tool.Source }
    }
    if (-not $env:JOSH_FILTER_PATH) { throw 'josh-filter not found. Run -Bootstrap or set JOSH_FILTER_PATH.' }

    $config = New-PesterConfiguration
    $config.Run.Path = (Join-Path $PSScriptRoot 'Import-CarbonGrpc.Tests.ps1')
    $config.Run.PassThru = $true
    $config.Output.Verbosity = 'Detailed'
    $config.TestResult.Enabled = $true
    $config.TestResult.OutputFormat = 'NUnitXml'
    $config.TestResult.OutputPath = (Join-Path $root 'results.xml')
    $result = Invoke-Pester -Configuration $config
    if ($result.FailedCount -gt 0) { throw "Pester failed: $($result.FailedCount) tests." }
    if ($result.PassedCount -lt 1) { throw 'No Pester tests executed.' }
    Write-Host "PASS: $($result.PassedCount) Pester tests; results saved at $root"

    if (-not $SkipPython) {
        $python = Get-Command python3 -CommandType Application -ErrorAction SilentlyContinue
        if (-not $python) { $python = Get-Command python -CommandType Application -ErrorAction SilentlyContinue }
        if (-not $python) { throw 'python3 is required for offline regression tests; use -SkipPython only when explicitly necessary.' }
        foreach ($file in @('InstallerContract.Tests.py', 'GitMechanics.Tests.py')) {
            $path = Join-Path $PSScriptRoot $file
            $logPath = Join-Path $root "$file.log"
            & $python.Source $path 2>&1 | Tee-Object -FilePath $logPath
            if ($LASTEXITCODE -ne 0) { throw "Offline regression failure: $file (exit $LASTEXITCODE); log $logPath" }
        }
        Write-Host 'PASS: offline installer and Git fixture tests.'
    }

} finally { if ($transcriptStarted) { Stop-Transcript | Out-Null } }
