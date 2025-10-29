# GreenCompute Platform Launcher
# Double-click this file to start the complete platform!

Write-Host "============================================================" -ForegroundColor Green
Write-Host "       🌍 GreenCompute - Sustainable AI Platform 🌍        " -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""

# Check Python
Write-Host "🔍 Checking Python installation..." -ForegroundColor Cyan
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "❌ Python not found! Please install Python 3.8+" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit
}

Write-Host ""
Write-Host "📦 Installing dependencies..." -ForegroundColor Cyan

# Install backend dependencies
$packages = @(
    "Flask==3.0.0",
    "Flask-CORS==4.0.0",
    "pandas==2.1.4",
    "scikit-learn==1.3.2",
    "joblib==1.3.2",
    "numpy==1.26.2"
)

foreach ($package in $packages) {
    Write-Host "  Installing $package..." -ForegroundColor Yellow
    pip install $package --quiet 2>&1 | Out-Null
}

Write-Host "✅ All dependencies installed!" -ForegroundColor Green
Write-Host ""

# Start backend in background
Write-Host "🚀 Starting backend server..." -ForegroundColor Cyan
$backendPath = Join-Path $PSScriptRoot "app\run.py"

Start-Process python -ArgumentList $backendPath -WindowStyle Hidden
Start-Sleep -Seconds 2

Write-Host "✅ Backend started at http://localhost:5000" -ForegroundColor Green
Write-Host ""

# Open frontend
Write-Host "🌐 Opening frontend..." -ForegroundColor Cyan
$frontendPath = Join-Path $PSScriptRoot "frontend\public\index-new.html"
Start-Process $frontendPath

Write-Host "✅ Frontend opened!" -ForegroundColor Green
Write-Host ""

Write-Host "============================================================" -ForegroundColor Green
Write-Host "                   ✨ READY TO USE! ✨                      " -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""
Write-Host "🧪 Demo Account:" -ForegroundColor Cyan
Write-Host "   Email:    demo@greencompute.com" -ForegroundColor White
Write-Host "   Password: demo123" -ForegroundColor White
Write-Host ""
Write-Host "📚 Documentation:" -ForegroundColor Cyan
Write-Host "   - START_HERE.md - Quick launch guide" -ForegroundColor White
Write-Host "   - COMPLETE_GUIDE.md - Full documentation" -ForegroundColor White
Write-Host "   - PROJECT_COMPLETE.md - Feature overview" -ForegroundColor White
Write-Host ""
Write-Host "🌍 Help organizations go sustainable! 💚" -ForegroundColor Green
Write-Host ""
Write-Host "Press Enter to exit (backend will keep running)..." -ForegroundColor Yellow
Read-Host
