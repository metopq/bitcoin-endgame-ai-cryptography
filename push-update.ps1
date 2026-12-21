$ErrorActionPreference = "Stop"

$RepoOwner = "metopq"
$RepoName = "bitcoin-endgame-ai-cryptography"
$RemoteUrl = "https://github.com/$RepoOwner/$RepoName.git"

Write-Host "=== Updating $RepoOwner/$RepoName ===" -ForegroundColor Cyan

if (-not (Test-Path ".git")) {
    git init -b main
}

git config user.name "Rashid"

if ((git remote) -contains "origin") {
    git remote set-url origin $RemoteUrl
} else {
    git remote add origin $RemoteUrl
}

git add -A
git commit -m "feat: add 10-experiment Python cryptographic lab, interactive dashboard, and test suite"
git -c credential.helper= -c credential.helper=manager push -u origin main

Write-Host "[SUCCESS] Pushed to https://github.com/$RepoOwner/$RepoName" -ForegroundColor Green
