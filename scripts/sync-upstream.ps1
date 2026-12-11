param(
    [string]$Remote = "upstream",
    [string]$Branch = "main"
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

git fetch $Remote
$behind = git rev-list --count "HEAD..$Remote/$Branch"
if ($behind -eq "0") {
    Write-Host "Already up to date with $Remote/$Branch."
    exit 0
}

Write-Host "Merging $behind commit(s) from $Remote/$Branch ..."
git merge --no-ff "$Remote/$Branch" -m "chore: sync $Remote/$Branch"

python -m py_compile (Get-ChildItem -Filter *.py | ForEach-Object FullName)
python -m pytest tests -q

Write-Host "Sync complete. Review CHANGELOG.md before pushing."
