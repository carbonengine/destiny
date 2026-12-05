#Requires -Version 7.4
[CmdletBinding()]
param([switch] $VerifyOnly, [switch] $StageArtifacts, [switch] $InstallHook)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
if (-not $IsLinux -or [Runtime.InteropServices.RuntimeInformation]::OSArchitecture -ne 'X64') {
    throw 'Build the Linux x86-64 workflow executables on a Linux x86-64 host.'
}
if ($VerifyOnly -and ($StageArtifacts -or $InstallHook)) {
    throw 'Verification and installation use separate modes.'
}

$repo = Split-Path -Parent $PSScriptRoot
$crate = Join-Path $repo '.github/workflows'
$target = 'x86_64-unknown-linux-musl'
$output = Join-Path $crate "target/$target/release"
$manifest = Join-Path $crate 'binary-provenance.json'
$names = @('ci-acceptance', 'ci-cluster', 'ci-docs', 'ci-package', 'ci-shadow')
$work = [IO.Directory]::CreateTempSubdirectory('destiny-workflow-build-').FullName
$variables = @('RUSTUP_TOOLCHAIN', 'RUSTFLAGS', 'CARGO_ENCODED_RUSTFLAGS', 'CARGO_TARGET_DIR',
    'CARGO_TARGET_X86_64_UNKNOWN_LINUX_MUSL_LINKER', 'RUSTC_WRAPPER', 'RUSTC_WORKSPACE_WRAPPER',
    'CARGO_INCREMENTAL', 'SOURCE_DATE_EPOCH')
$prior = @{}
foreach ($key in $variables) { $prior[$key] = [Environment]::GetEnvironmentVariable($key) }

function Get-Digest([string] $Path) {
    (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}

Push-Location -LiteralPath $crate
try {
    foreach ($key in $variables) { [Environment]::SetEnvironmentVariable($key, $null) }
    $env:CARGO_TARGET_DIR = $work
    $env:CARGO_INCREMENTAL = '0'
    $env:SOURCE_DATE_EPOCH = '1'
    # rustup selects the repository's exact toolchain, components and target.
    & rustup show active-toolchain
    & cargo fmt --all -- --check
    & cargo clippy --all-targets --all-features --locked -- -D warnings
    & cargo test --all-targets --locked

    $cargoHome = if ($env:CARGO_HOME) { [IO.Path]::GetFullPath($env:CARGO_HOME) } else { Join-Path $HOME '.cargo' }
    $flags = @('-Ctarget-cpu=x86-64', '-Clinker=rust-lld', '-Clinker-flavor=ld.lld', '-Clink-self-contained=yes')
    $env:CARGO_ENCODED_RUSTFLAGS = ($flags + @("--remap-path-prefix=$repo=/workspace", "--remap-path-prefix=$cargoHome=/cargo")) -join [char]31
    & cargo build --release --locked --target $target --bins

    $source = [ordered]@{}
    $inputs = @('Cargo.toml', 'Cargo.lock', 'rust-toolchain.toml') | ForEach-Object { Get-Item -LiteralPath $_ }
    if (Test-Path -LiteralPath 'build.rs') { $inputs += Get-Item -LiteralPath 'build.rs' }
    $inputs += Get-Item -LiteralPath $PSCommandPath
    $inputs += Get-ChildItem -LiteralPath 'src', 'tests' -Recurse -File
    foreach ($item in ($inputs | Sort-Object -Property FullName)) {
        if ($item.LinkType) { throw "Workflow input must be a regular file: $($item.FullName)" }
        $relative = [IO.Path]::GetRelativePath($repo, $item.FullName)
        $source[$relative] = Get-Digest $item.FullName
    }

    $hashes = [ordered]@{}
    $built = Join-Path $work "$target/release"
    foreach ($name in $names) {
        $path = Join-Path $built $name
        $kind = & file --brief -- $path
        if ($kind -notmatch 'ELF 64-bit.*x86-64' -or $kind -notmatch 'static(ally|-pie) linked') {
            throw "Unexpected executable format for ${name}: $kind"
        }
        $hashes[$name] = Get-Digest $path
    }
    $record = [ordered]@{
        target = $target
        rustc = (& rustc --version --verbose | Out-String).Trim()
        flags = $flags + @('--remap-path-prefix=<repo>=/workspace', '--remap-path-prefix=<cargo-home>=/cargo')
        source = $source
        executables = $hashes
    }
    $json = ($record | ConvertTo-Json -Depth 10) + "`n"

    if ($VerifyOnly) {
        if ([IO.File]::ReadAllText($manifest) -cne $json) {
            throw 'The clean build differs from the checked-in source or executable provenance.'
        }
        foreach ($name in $names) {
            if ((Get-Digest (Join-Path $output $name)) -cne $hashes[$name]) {
                throw "Checked-in executable differs from the clean build: $name"
            }
        }
        Write-Host 'Clean locked build reproduced all five checked-in executables.'
        return
    }
    [void][IO.Directory]::CreateDirectory($output)
    foreach ($name in $names) {
        $path = Join-Path $output $name
        # Replace the directory entry independently of any old Cargo hard link.
        $pending = "$path.$PID.tmp"
        try {
            Copy-Item -LiteralPath (Join-Path $built $name) -Destination $pending -Force
            & chmod 755 -- $pending
            [IO.File]::Move($pending, $path, $true)
        } finally { Remove-Item -LiteralPath $pending -Force -ErrorAction SilentlyContinue }
    }
    [IO.File]::WriteAllText($manifest, $json)
    if ($StageArtifacts) {
        $files = @('.github/workflows/Cargo.toml', '.github/workflows/Cargo.lock', '.github/workflows/rust-toolchain.toml',
            '.github/workflows/src', '.github/workflows/tests', '.github/workflows/binary-provenance.json',
            '.github/workflows/destiny-shadow.yml', '.github/workflows/destiny-docs.yml', '.github/workflows/verify-rust-workflows.yml',
            '.githooks/pre-push', '.gitignore', 'tools/Install-RustWorkflows.ps1')
        $files += $names | ForEach-Object { ".github/workflows/target/$target/release/$_" }
        & git -C $repo add -- @files
        & git -C $repo diff --cached --check
    }
    if ($InstallHook) { & git -C $repo config --local core.hooksPath .githooks }
    Write-Host 'Installed five optimized static workflow executables and their provenance.'
} finally {
    Pop-Location
    foreach ($key in $variables) { [Environment]::SetEnvironmentVariable($key, $prior[$key]) }
    Remove-Item -LiteralPath $work -Recurse -Force
}
