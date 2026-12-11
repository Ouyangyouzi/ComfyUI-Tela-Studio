param(
    [string]$Executable = ""
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

if (-not $Executable) {
    $active = Join-Path $root ".runtime\active.json"
    if (Test-Path $active) {
        $payload = Get-Content $active -Raw | ConvertFrom-Json
        if ($payload.exe) { $Executable = $payload.exe }
    }
}
if (-not $Executable) {
    $found = Get-ChildItem (Join-Path $root ".runtime") -Recurse -Filter "tela.exe" -ErrorAction SilentlyContinue |
        Select-Object -First 1
    if ($found) { $Executable = $found.FullName }
}
if (-not $Executable -or -not (Test-Path $Executable)) {
    throw "Tela executable not found. Run: python install.py"
}

$version = & $Executable --version 2>&1 | Select-Object -First 1
Write-Host "runtime: $Executable"
Write-Host "version: $version"

$help = & $Executable --help 2>&1 | Out-String
$latent = $help -match "latent\.safetensors" -and $help -match "--canvas"
Write-Host "latent canvas: $(if ($latent) { 'supported' } else { 'not supported (needs 0.5.19+)' })"
