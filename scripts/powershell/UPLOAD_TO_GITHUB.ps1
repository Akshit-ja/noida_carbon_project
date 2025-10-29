# Automated GitHub Upload Script for GreenCompute
# This script helps you upload your project to GitHub

$projectRoot = "d:\github projects\noida_carbon_project"
Set-Location $projectRoot

Write-Host "`n╔════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                                                    ║" -ForegroundColor Cyan
Write-Host "║     UPLOAD TO GITHUB - INTERACTIVE SETUP           ║" -ForegroundColor Green
Write-Host "║                                                    ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

# Check if git is installed
Write-Host "[1/8] Checking if Git is installed..." -ForegroundColor Cyan
try {
    $gitVersion = git --version 2>$null
    Write-Host "   [OK] Git installed: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "   [ERROR] Git is not installed!" -ForegroundColor Red
    Write-Host "`n   Please download and install Git from:" -ForegroundColor Yellow
    Write-Host "   https://git-scm.com/download/win`n" -ForegroundColor White
    Write-Host "   After installing, run this script again.`n" -ForegroundColor Yellow
    pause
    exit 1
}

# Check if already initialized
Write-Host "`n[2/8] Checking Git repository status..." -ForegroundColor Cyan
if (Test-Path ".git") {
    Write-Host "   [INFO] Git repository already initialized" -ForegroundColor Yellow
    Write-Host "   Checking current status...`n" -ForegroundColor Yellow
    git status
    Write-Host "`n"
    $reinit = Read-Host "Do you want to continue with existing repo? (Y/N)"
    if ($reinit -ne 'Y' -and $reinit -ne 'y') {
        Write-Host "`n   Exiting...`n" -ForegroundColor Yellow
        exit 0
    }
} else {
    Write-Host "   [OK] No git repository found - will create new one" -ForegroundColor Green
    
    # Initialize git
    Write-Host "`n[3/8] Initializing Git repository..." -ForegroundColor Cyan
    git init
    Write-Host "   [OK] Git repository initialized" -ForegroundColor Green
}

# Configure git user
Write-Host "`n[4/8] Configuring Git user..." -ForegroundColor Cyan
$currentUser = git config user.name 2>$null
$currentEmail = git config user.email 2>$null

if ($currentUser -and $currentEmail) {
    Write-Host "   [INFO] Current configuration:" -ForegroundColor Yellow
    Write-Host "   Name: $currentUser" -ForegroundColor White
    Write-Host "   Email: $currentEmail" -ForegroundColor White
    $changeUser = Read-Host "`n   Keep these settings? (Y/N)"
    if ($changeUser -eq 'N' -or $changeUser -eq 'n') {
        $currentUser = $null
        $currentEmail = $null
    }
}

if (-not $currentUser) {
    $userName = Read-Host "`n   Enter your name (e.g., John Doe)"
    git config user.name "$userName"
    Write-Host "   [OK] Name set to: $userName" -ForegroundColor Green
}

if (-not $currentEmail) {
    $userEmail = Read-Host "   Enter your email (e.g., john@example.com)"
    git config user.email "$userEmail"
    Write-Host "   [OK] Email set to: $userEmail" -ForegroundColor Green
}

# Add files
Write-Host "`n[5/8] Adding files to Git..." -ForegroundColor Cyan
Write-Host "   Analyzing files (this may take a moment)...`n" -ForegroundColor Yellow

git add .

$gitStatus = git status --short
if ($gitStatus) {
    Write-Host "   [OK] Files staged for commit" -ForegroundColor Green
    Write-Host "`n   Files to be committed:" -ForegroundColor Cyan
    git status --short | ForEach-Object { 
        if ($_ -match "^A\s+(.+)") {
            Write-Host "   [+] $($matches[1])" -ForegroundColor Green
        }
    } | Select-Object -First 20
    
    $totalFiles = (git status --short | Measure-Object).Count
    if ($totalFiles -gt 20) {
        Write-Host "   ... and $($totalFiles - 20) more files" -ForegroundColor Gray
    }
    Write-Host "`n   Total: $totalFiles files" -ForegroundColor White
} else {
    Write-Host "   [INFO] No changes to commit (repository may be up to date)" -ForegroundColor Yellow
}

# Commit
Write-Host "`n[6/8] Creating initial commit..." -ForegroundColor Cyan
$commitMessage = Read-Host "   Enter commit message (or press Enter for default)"
if (-not $commitMessage) {
    $commitMessage = "Initial commit: GreenCompute - Sustainable AI Platform"
}

try {
    git commit -m "$commitMessage"
    Write-Host "   [OK] Changes committed successfully" -ForegroundColor Green
} catch {
    Write-Host "   [INFO] Nothing to commit (working tree clean)" -ForegroundColor Yellow
}

# GitHub repository setup
Write-Host "`n[7/8] GitHub Repository Setup" -ForegroundColor Cyan
Write-Host "`n   Now you need to create a repository on GitHub:`n" -ForegroundColor Yellow

Write-Host "   Step 1: Go to https://github.com/new" -ForegroundColor White
Write-Host "   Step 2: Fill in repository details:" -ForegroundColor White
Write-Host "           - Name: noida_carbon_project (or greencompute)" -ForegroundColor Gray
Write-Host "           - Description: Sustainable AI & Carbon-Aware Platform" -ForegroundColor Gray
Write-Host "           - Visibility: Public or Private (your choice)" -ForegroundColor Gray
Write-Host "           - DO NOT add README or .gitignore (we have them)" -ForegroundColor Red
Write-Host "   Step 3: Click 'Create repository'`n" -ForegroundColor White

$openBrowser = Read-Host "   Open GitHub in browser now? (Y/N)"
if ($openBrowser -eq 'Y' -or $openBrowser -eq 'y') {
    Start-Process "https://github.com/new"
    Write-Host "`n   [OK] Opening GitHub in browser..." -ForegroundColor Green
    Write-Host "   Waiting for you to create the repository...`n" -ForegroundColor Yellow
}

Write-Host "`n   After creating the repo, you'll see the repository URL." -ForegroundColor Cyan
Write-Host "   It looks like: https://github.com/YOUR_USERNAME/REPO_NAME.git`n" -ForegroundColor White

$repoUrl = Read-Host "   Paste your repository URL here"

if (-not $repoUrl) {
    Write-Host "`n   [ERROR] No URL provided. Exiting...`n" -ForegroundColor Red
    Write-Host "   You can manually push later with these commands:" -ForegroundColor Yellow
    Write-Host "   git remote add origin YOUR_REPO_URL" -ForegroundColor White
    Write-Host "   git branch -M main" -ForegroundColor White
    Write-Host "   git push -u origin main`n" -ForegroundColor White
    pause
    exit 1
}

# Add remote
Write-Host "`n[8/8] Connecting to GitHub and uploading..." -ForegroundColor Cyan

# Check if remote already exists
$existingRemote = git remote get-url origin 2>$null
if ($existingRemote) {
    Write-Host "   [INFO] Remote 'origin' already exists: $existingRemote" -ForegroundColor Yellow
    $changeRemote = Read-Host "   Replace with new URL? (Y/N)"
    if ($changeRemote -eq 'Y' -or $changeRemote -eq 'y') {
        git remote remove origin
        git remote add origin $repoUrl
        Write-Host "   [OK] Remote URL updated" -ForegroundColor Green
    }
} else {
    git remote add origin $repoUrl
    Write-Host "   [OK] Remote added: $repoUrl" -ForegroundColor Green
}

# Rename branch to main
Write-Host "`n   Renaming branch to 'main'..." -ForegroundColor Cyan
git branch -M main
Write-Host "   [OK] Branch renamed to 'main'" -ForegroundColor Green

# Push to GitHub
Write-Host "`n   Pushing to GitHub..." -ForegroundColor Cyan
Write-Host "   (You may be asked for credentials)`n" -ForegroundColor Yellow
Write-Host "   USERNAME: Your GitHub username" -ForegroundColor Gray
Write-Host "   PASSWORD: Use a Personal Access Token (NOT your password!)" -ForegroundColor Red
Write-Host "`n   How to get a token:" -ForegroundColor Cyan
Write-Host "   1. Go to: https://github.com/settings/tokens" -ForegroundColor White
Write-Host "   2. Click 'Generate new token (classic)'" -ForegroundColor White
Write-Host "   3. Select 'repo' scope" -ForegroundColor White
Write-Host "   4. Copy the token and use it as password`n" -ForegroundColor White

$pushResult = git push -u origin main 2>&1

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n╔════════════════════════════════════════════════════╗" -ForegroundColor Green
    Write-Host "║                                                    ║" -ForegroundColor Green
    Write-Host "║          UPLOAD SUCCESSFUL!                        ║" -ForegroundColor White
    Write-Host "║                                                    ║" -ForegroundColor Green
    Write-Host "╚════════════════════════════════════════════════════╝`n" -ForegroundColor Green
    
    Write-Host "Your project is now on GitHub!" -ForegroundColor Green
    Write-Host "`nRepository URL:" -ForegroundColor Cyan
    $viewUrl = $repoUrl -replace '\.git$', ''
    Write-Host "   $viewUrl`n" -ForegroundColor White
    
    $openRepo = Read-Host "Open repository in browser? (Y/N)"
    if ($openRepo -eq 'Y' -or $openRepo -eq 'y') {
        Start-Process $viewUrl
    }
    
    Write-Host "`n" -ForegroundColor Cyan
    Write-Host "Next Steps:" -ForegroundColor Yellow
    Write-Host "   1. View your repo: $viewUrl" -ForegroundColor White
    Write-Host "   2. Add repository description on GitHub" -ForegroundColor White
    Write-Host "   3. Add topics/tags (sustainability, ai, flask)" -ForegroundColor White
    Write-Host "   4. Share the link with others!`n" -ForegroundColor White
    
    Write-Host "Future Updates:" -ForegroundColor Yellow
    Write-Host "   git add ." -ForegroundColor Gray
    Write-Host "   git commit -m 'Your message'" -ForegroundColor Gray
    Write-Host "   git push`n" -ForegroundColor Gray
    
} else {
    Write-Host "`n[ERROR] Push failed!" -ForegroundColor Red
    Write-Host "`n$pushResult`n" -ForegroundColor Yellow
    
    Write-Host "Common issues:" -ForegroundColor Cyan
    Write-Host "   1. Authentication failed" -ForegroundColor Yellow
    Write-Host "      - Use Personal Access Token, not password" -ForegroundColor White
    Write-Host "      - Get token from: https://github.com/settings/tokens`n" -ForegroundColor White
    
    Write-Host "   2. Repository doesn't exist" -ForegroundColor Yellow
    Write-Host "      - Create it on GitHub first: https://github.com/new`n" -ForegroundColor White
    
    Write-Host "   3. Wrong URL" -ForegroundColor Yellow
    Write-Host "      - Check the URL is correct`n" -ForegroundColor White
    
    Write-Host "Manual push command:" -ForegroundColor Cyan
    Write-Host "   git push -u origin main`n" -ForegroundColor White
}

Write-Host "See GITHUB_UPLOAD_GUIDE.md for detailed documentation.`n" -ForegroundColor Cyan
pause
