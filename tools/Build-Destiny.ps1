#Requires -Version 7.4

<#
.SYNOPSIS
Configures, builds, and tests Destiny with an out-of-source CMake build.

.DESCRIPTION
Defaults to the Release preset for the current host. The Linux preset uses
a pinned Carbon Linux port to build the native dependencies with vcpkg.

.PARAMETER Preset
CMake configure preset. Omit this to select Release for the host.

.PARAMETER BuildDirectory
Build directory. Relative paths are resolved from the repository root.

.PARAMETER Jobs
Maximum parallel jobs for the build and tests. Also used for vcpkg unless
VCPKG_MAX_CONCURRENCY is already set.

.PARAMETER SkipTests
Builds the engine with CMake testing disabled.

.EXAMPLE
pwsh -NoProfile -File ./tools/Build-Destiny.ps1 -Jobs 4
#>
[CmdletBinding()]
param(
    [string] $Preset,
    [string] $BuildDirectory,
    [ValidateRange(1, [int]::MaxValue)]
    [int] $Jobs = [Math]::Min([Environment]::ProcessorCount, 4),
    [switch] $SkipTests
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false

function Invoke-BuildCommand {
    param([string] $Command, [string[]] $Arguments)

    & $Command @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$Command failed with exit code ${LASTEXITCODE} ($($Arguments[0]))."
    }
}

function Save-VcpkgDistfile {
    param([string] $Path, [string] $Url, [string] $Sha512)

    if (Test-Path -LiteralPath $Path -PathType Leaf) {
        return
    }

    [void] [IO.Directory]::CreateDirectory((Split-Path -Parent $Path))
    $temporary = "$Path.$([Guid]::NewGuid().ToString('N')).part"
    try {
        Invoke-BuildCommand curl @('--fail', '--location', '--silent', '--show-error',
            '--connect-timeout', '10', '--max-time', '90', '--output', $temporary, $Url)
        if ((Get-FileHash -LiteralPath $temporary -Algorithm SHA512).Hash -ne $Sha512) {
            throw "Archive checksum mismatch for $Url."
        }
        Move-Item -LiteralPath $temporary -Destination $Path -Force
    } finally {
        if (Test-Path -LiteralPath $temporary) {
            Remove-Item -LiteralPath $temporary
        }
    }
}

$repoRoot = Split-Path -Parent $PSScriptRoot
if (-not $Preset) {
    $architecture = [Runtime.InteropServices.RuntimeInformation]::OSArchitecture
    $Preset = if ($IsLinux -and $architecture -eq 'X64') {
        'x64-linux-release'
    } elseif ($IsWindows -and $architecture -eq 'X64') {
        'x64-windows-release'
    } elseif ($IsMacOS -and $architecture -in @('X64', 'Arm64')) {
        "$($architecture.ToString().ToLowerInvariant())-osx-release"
    } else {
        throw "No Destiny Release preset for this host ($architecture). Select a compatible -Preset."
    }
}

if (-not $BuildDirectory) {
    $BuildDirectory = ".cmake-build-$Preset"
}
$BuildDirectory = [IO.Path]::GetFullPath($BuildDirectory, $repoRoot)

$vcpkgJobs = $env:VCPKG_MAX_CONCURRENCY
Push-Location -LiteralPath $repoRoot
try {
    if (-not $vcpkgJobs) {
        $env:VCPKG_MAX_CONCURRENCY = $Jobs.ToString()
    }

    Invoke-BuildCommand git @('submodule', 'update', '--init', '--',
        'vendor/github.com/microsoft/vcpkg', 'vendor/github.com/carbonengine/vcpkg-registry')

    if ($Preset -eq 'x64-linux-release') {
        $linuxPorts = Join-Path $repoRoot 'build/carbon-linux'
        $linuxRevision = '8c580d47894249519e058403cc7de8c6e47ad639'
        if (-not (Test-Path -LiteralPath (Join-Path $linuxPorts '.git'))) {
            Invoke-BuildCommand git @('init', '--quiet', $linuxPorts)
        }
        $checkout = & git -C $linuxPorts rev-parse --verify --quiet HEAD
        if ($LASTEXITCODE -ne 0 -or $checkout -ne $linuxRevision) {
            Invoke-BuildCommand git @('-C', $linuxPorts, 'fetch', '--depth', '1',
                'https://github.com/giobuilds/carbon-engine.git', $linuxRevision)
            Invoke-BuildCommand git @('-C', $linuxPorts, 'checkout', '--detach', $linuxRevision)
        }
        Invoke-BuildCommand git @('-C', $linuxPorts, 'config', '--local',
            'submodule.vcpkg-registry.url', 'https://github.com/giobuilds/vcpkg-registry.git')
        Invoke-BuildCommand git @('-C', $linuxPorts,
            'submodule', 'update', '--init', '--depth', '1', '--', 'vcpkg-registry')

        # Scheduler's CMake export must point to the installed Python module in bin.
        $layoutPatch = Join-Path $repoRoot 'cmake/carbon-linux-scheduler-layout.patch'
        & git -C $linuxPorts apply --reverse --check $layoutPatch 2>$null
        if ($LASTEXITCODE -ne 0) {
            Invoke-BuildCommand git @('-C', $linuxPorts, 'apply', $layoutPatch)
        }

        if (-not $env:X_VCPKG_ASSET_SOURCES) {
            $downloads = if ($env:VCPKG_DOWNLOADS) {
                [IO.Path]::GetFullPath($env:VCPKG_DOWNLOADS, $repoRoot)
            } else {
                Join-Path $repoRoot 'vendor/github.com/microsoft/vcpkg/downloads'
            }
            # These mirrors serve the exact archives pinned by the vcpkg ports.
            $sqlite = @{
                Path = Join-Path $downloads 'sqlite-autoconf-3490200.zip'
                Url = 'https://distfiles.macports.org/sqlite3/sqlite-autoconf-3490200.tar.gz'
                Sha512 = '59bbed0f49bcc17abcc3ba180858c7a7128038e43fd0b24a786505f0223340f85eb956e64a2b66e245d0b8d0769daa5e4688ae4686c64fc8ff91c546acce0070'
            }
            $openssl = @{
                Path = Join-Path $downloads 'openssl-1.1.1k.tar.gz'
                Url = 'https://github.com/openssl/openssl/releases/download/OpenSSL_1_1_1k/openssl-1.1.1k.tar.gz'
                Sha512 = '73cd042d4056585e5a9dd7ab68e7c7310a3a4c783eafa07ab0b560e7462b924e4376436a6d38a155c687f6942a881cfc0c1b9394afcde1d8c46bf396e7d51121'
            }
            Save-VcpkgDistfile @sqlite
            Save-VcpkgDistfile @openssl
        }
    }

    $testing = if ($SkipTests) { 'OFF' } else { 'ON' }
    Invoke-BuildCommand cmake @('--preset', $Preset, '-B', $BuildDirectory, '-G', 'Ninja',
        "-DBUILD_TESTING=$testing", '-DCMAKE_EXPORT_COMPILE_COMMANDS=ON')
    Invoke-BuildCommand cmake @('--build', $BuildDirectory, '--parallel', $Jobs.ToString())

    if (-not $SkipTests) {
        Invoke-BuildCommand ctest @('--test-dir', $BuildDirectory, '--output-on-failure',
            '--no-tests=error', '--parallel', $Jobs.ToString())
    }
} finally {
    Pop-Location
    $env:VCPKG_MAX_CONCURRENCY = $vcpkgJobs
}
