$ErrorActionPreference = "Stop"

$RepoOwner = "metopq"
$RepoName = "bitcoin-endgame-ai-cryptography"
$RemoteUrl = "https://github.com/$RepoOwner/$RepoName.git"

Write-Host "=== BITCOIN ENDGAME: Stage 1 GitHub Publisher ===" -ForegroundColor Cyan

# Check if remote repository exists on GitHub
$repoExists = $false
try {
    $resp = Invoke-WebRequest -Uri "https://api.github.com/repos/$RepoOwner/$RepoName" -Method Get -UseBasicParsing -ErrorAction Stop
    if ($resp.StatusCode -eq 200) {
        $repoExists = $true
        Write-Host "[OK] Remote repository exists: https://github.com/$RepoOwner/$RepoName" -ForegroundColor Green
    }
} catch {
    Write-Host "[INFO] Repository $RepoOwner/$RepoName does not exist yet on GitHub." -ForegroundColor Yellow
    $newUrl = "https://github.com/new?name=$RepoName&visibility=public&description=Independent+cryptographic+security+investigation+of+Bitcoin+under+AI,+mathematical,+and+quantum+threats"
    Write-Host "Opening GitHub Create Repository page in your browser..." -ForegroundColor Cyan
    Start-Process $newUrl
    Write-Host "1. Click 'Create repository' (leave README, .gitignore, and License UNCHECKED)." -ForegroundColor White
    Read-Host "2. Press ENTER here once the empty repository is created"
}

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
git commit -m "feat(stage-1): complete global research, primary source audit, and verification suite"
git -c credential.helper= -c credential.helper=manager push -u origin main --force

Write-Host ""
Write-Host "[SUCCESS] Pushed Stage 1 to https://github.com/$RepoOwner/$RepoName" -ForegroundColor Green
