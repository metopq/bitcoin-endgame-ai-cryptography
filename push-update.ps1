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

# Remove obsolete files from earlier layout
if (Test-Path "tests/test_stage1_suite.py") { Remove-Item "tests/test_stage1_suite.py" -Force }
if (Test-Path "push-stage1.ps1") { Remove-Item "push-stage1.ps1" -Force }

git add -A
git commit -m "feat: add BIP-39, search-space, elliptic-curve, hash, and quantum mathematical suite"
git -c credential.helper= -c credential.helper=manager push -u origin main

Write-Host "[SUCCESS] Pushed to https://github.com/$RepoOwner/$RepoName" -ForegroundColor Green
