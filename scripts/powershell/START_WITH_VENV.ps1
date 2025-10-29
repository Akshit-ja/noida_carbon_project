# GreenCompute - Virtual Environment Launcher
# PowerShell Script

Write-Host "============================================================" -ForegroundColor Green
Write-Host "    🌍 GreenCompute - Virtual Environment Setup 🌍         " -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""

# Set location
Set-Location "d:\github projects\noida_carbon_project"

# Check Python
Write-Host "🔍 Checking Python version..." -ForegroundColor Cyan
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Found: $pythonVersion" -ForegroundColor Green
    
    # Check if Python 3.13
    if ($pythonVersion -like "*3.13*") {
        Write-Host ""
        Write-Host "⚠️  WARNING: Python 3.13 detected!" -ForegroundColor Yellow
        Write-Host "   Python 3.13 has compatibility issues with virtual environments." -ForegroundColor Yellow
        Write-Host "   Recommended: Install Python 3.11 or 3.12" -ForegroundColor Yellow
        Write-Host ""
        $continue = Read-Host "Continue anyway? (y/n)"
        if ($continue -ne 'y') {
            Write-Host ""
            Write-Host "📚 See SETUP_VENV.md for instructions on installing Python 3.11/3.12" -ForegroundColor Cyan
            Read-Host "Press Enter to exit"
            exit
        }
    }
} catch {
    Write-Host "❌ Python not found! Please install Python 3.11 or 3.12" -ForegroundColor Red
    Write-Host "   Download from: https://www.python.org/downloads/" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit
}

Write-Host ""

# Check for virtual environment
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "✅ Virtual environment found!" -ForegroundColor Green
} else {
    Write-Host "⚠️  No virtual environment found." -ForegroundColor Yellow
    $create = Read-Host "Create new virtual environment? (y/n)"
    
    if ($create -eq 'y') {
        Write-Host ""
        Write-Host "🔨 Creating virtual environment..." -ForegroundColor Cyan
        python -m venv venv
        
        if ($LASTEXITCODE -ne 0) {
            Write-Host ""
            Write-Host "❌ Failed to create virtual environment!" -ForegroundColor Red
            Write-Host ""
            Write-Host "💡 Solutions:" -ForegroundColor Yellow
            Write-Host "   1. Install Python 3.11 or 3.12 from https://www.python.org/downloads/" -ForegroundColor White
            Write-Host "   2. Make sure Python is added to PATH" -ForegroundColor White
            Write-Host "   3. See SETUP_VENV.md for detailed instructions" -ForegroundColor White
            Write-Host ""
            Read-Host "Press Enter to exit"
            exit
        }
        
        Write-Host "✅ Virtual environment created!" -ForegroundColor Green
    } else {
        Write-Host "Exiting..." -ForegroundColor Yellow
        exit
    }
}

Write-Host ""

# Activate virtual environment
Write-Host "🚀 Activating virtual environment..." -ForegroundColor Cyan
& ".\venv\Scripts\Activate.ps1"
Write-Host "✅ Virtual environment activated! (venv)" -ForegroundColor Green
Write-Host ""

# Check dependencies
Write-Host "📦 Checking dependencies..." -ForegroundColor Cyan
$flaskInstalled = python -c "import flask" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "⚠️  Dependencies not installed. Installing now..." -ForegroundColor Yellow
    Write-Host ""
    
    # Upgrade pip
    Write-Host "   Upgrading pip..." -ForegroundColor White
    python -m pip install --upgrade pip | Out-Null
    
    # Install packages
    Write-Host "   Installing Flask..." -ForegroundColor White
    pip install Flask==3.0.0 --quiet
    
    Write-Host "   Installing Flask-CORS..." -ForegroundColor White
    pip install Flask-CORS==4.0.0 --quiet
    
    Write-Host "   Installing pandas..." -ForegroundColor White
    pip install pandas==2.1.4 --quiet
    
    Write-Host "   Installing scikit-learn..." -ForegroundColor White
    pip install scikit-learn==1.3.2 --quiet
    
    Write-Host "   Installing joblib..." -ForegroundColor White
    pip install joblib==1.3.2 --quiet
    
    Write-Host "   Installing numpy..." -ForegroundColor White
    pip install numpy==1.26.2 --quiet
    
    Write-Host ""
    Write-Host "✅ All dependencies installed!" -ForegroundColor Green
} else {
    Write-Host "✅ Dependencies already installed!" -ForegroundColor Green
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "                🚀 Starting Backend Server                 " -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""

# Start backend
Set-Location "app"
python run.py

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "❌ Server failed to start!" -ForegroundColor Red
    Write-Host ""
    Write-Host "💡 Troubleshooting:" -ForegroundColor Yellow
    Write-Host "   1. Check if all files are present in the app folder" -ForegroundColor White
    Write-Host "   2. See error messages above" -ForegroundColor White
    Write-Host "   3. Check SETUP_VENV.md for help" -ForegroundColor White
    Write-Host ""
}

Read-Host "Press Enter to exit"
