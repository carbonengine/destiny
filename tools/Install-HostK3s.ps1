#Requires -Version 7.4
# K3s is installed as a systemd service directly on CachyOS, never in Docker or Kind.
[CmdletBinding()]
param(
    [switch] $Install,
    [switch] $RefreshKubeconfig
)

$ErrorActionPreference = 'Stop'
if (-not $IsLinux) { throw 'This script requires a CachyOS Linux host.' }
$osRelease = Get-Content -LiteralPath '/etc/os-release' -Raw
if ($osRelease -notmatch '(?m)^ID="?cachyos"?\s*$') {
    throw 'Run this script on a CachyOS host.'
}
if ((Test-Path '/.dockerenv') -or (Test-Path '/run/.containerenv')) {
    throw 'Refusing to run Kubernetes setup inside a container.'
}
$virtualization = & systemd-detect-virt --container
if ($LASTEXITCODE -eq 0) { throw "Detected a container host: $virtualization" }
if (-not (Test-Path '/run/systemd/system')) { throw 'systemd is not running on this host.' }

$k3s = Get-Command k3s -ErrorAction SilentlyContinue
if (-not $k3s -and -not $Install) {
    throw 'K3s is missing. Run: pwsh -File tools/Install-HostK3s.ps1 -Install'
}
if ($Install) {
    if (-not $k3s) {
        $installer = Join-Path ([IO.Path]::GetTempPath()) "destiny-k3s-$PID.sh"
        try {
            & curl --proto '=https' --tlsv1.2 --fail --silent --show-error --location --output $installer 'https://get.k3s.io'
            if ($LASTEXITCODE -ne 0) { throw 'Could not download K3s installer.' }
            & sudo env 'INSTALL_K3S_EXEC=server --disable=traefik' sh $installer
            if ($LASTEXITCODE -ne 0) { throw 'Host K3s installation failed.' }
        } finally {
            Remove-Item -LiteralPath $installer -Force -ErrorAction SilentlyContinue
        }
    }
    & sudo systemctl enable --now k3s
    if ($LASTEXITCODE -ne 0) { throw 'Could not enable the host K3s service.' }
}

& sudo systemctl is-active --quiet k3s
if ($LASTEXITCODE -ne 0) {
    throw 'K3s is not active. Inspect: sudo journalctl -u k3s --no-pager -n 100'
}
$destinationDir = Join-Path $HOME '.kube'
$destination = Join-Path $destinationDir 'destiny-k3s.yaml'
if ($RefreshKubeconfig -or -not (Test-Path -LiteralPath $destination)) {
    [void][IO.Directory]::CreateDirectory($destinationDir)
    $sourceLines = & sudo cat /etc/rancher/k3s/k3s.yaml
    if ($LASTEXITCODE -ne 0 -or -not $sourceLines) {
        throw 'Unable to read the host K3s kubeconfig.'
    }
    [IO.File]::WriteAllText($destination, (($sourceLines -join [Environment]::NewLine) + [Environment]::NewLine))
    & chmod 600 -- $destination
    if ($LASTEXITCODE -ne 0) { throw 'Could not restrict kubeconfig permissions.' }
}
& k3s kubectl --kubeconfig $destination get nodes -o wide
if ($LASTEXITCODE -ne 0) { throw 'Host Kubernetes node verification failed.' }
Write-Host "Native host K3s is active; kubeconfig: $destination"
Write-Host 'Set KUBECONFIG to the printed path in your PowerShell session before kubectl deploys.'
