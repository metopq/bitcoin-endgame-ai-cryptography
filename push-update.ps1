$ErrorActionPreference = "Stop"

$RepoOwner = "metopq"
$RepoName = "bitcoin-endgame-ai-cryptography"
$RemoteUrl = "https://github.com/$RepoOwner/$RepoName.git"

Write-Host "=== Publishing Verified Release to $RepoOwner/$RepoName ===" -ForegroundColor Cyan

if (-not (Test-Path ".git")) {
    git init -b main
}

git config user.name "Rashid"

if ((git remote) -contains "origin") {
    git remote set-url origin $RemoteUrl
} else {
    git remote add origin $RemoteUrl
}

# Remove superseded files from earlier iterations cleanly
Get-ChildItem -Path "docs" -Filter "[0-9][0-9]_*.md" -ErrorAction SilentlyContinue | Remove-Item -Force
if (Test-Path "dashboard") { Remove-Item "dashboard" -Recurse -Force }
if (Test-Path "data/verified_repositories.json") { Remove-Item "data/verified_repositories.json" -Force }
if (Test-Path "data/historical_vulnerabilities.json") { Remove-Item "data/historical_vulnerabilities.json" -Force }

git add -A
git commit -m "docs(conclusion): add final scientific conclusion, executive summary, findings matrix, and verified audit reports"
git -c credential.helper= -c credential.helper=manager push -u origin main

Write-Host "[SUCCESS] Pushed verified release to https://github.com/$RepoOwner/$RepoName" -ForegroundColor Green
