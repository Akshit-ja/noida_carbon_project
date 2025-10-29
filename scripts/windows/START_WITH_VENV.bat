@echo off
COLOR 0A
echo ============================================================
echo     🌍 GreenCompute - Virtual Environment Setup 🌍        
echo ============================================================
echo.

echo 🔍 Checking Python version...
python --version
echo.

echo 📦 Checking if virtual environment exists...
if exist venv\Scripts\activate.bat (
    echo ✅ Virtual environment found!
    goto :activate
) else (
    echo ⚠️  No virtual environment found.
    echo.
    choice /C YN /M "Create new virtual environment"
    if errorlevel 2 goto :end
    if errorlevel 1 goto :create
)

:create
echo.
echo 🔨 Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo.
    echo ❌ Failed to create virtual environment!
    echo.
    echo 💡 If you're using Python 3.13, please install Python 3.11 or 3.12
    echo    Download from: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)
echo ✅ Virtual environment created!
echo.

:activate
echo 🚀 Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment!
    pause
    exit /b 1
)
echo ✅ Virtual environment activated!
echo.

echo 📦 Checking dependencies...
python -c "import flask" 2>nul
if errorlevel 1 (
    echo ⚠️  Dependencies not installed. Installing now...
    echo.
    python -m pip install --upgrade pip
    pip install Flask==3.0.0 Flask-CORS==4.0.0 pandas==2.1.4 scikit-learn==1.3.2 joblib==1.3.2 numpy==1.26.2
    echo.
    echo ✅ Dependencies installed!
) else (
    echo ✅ Dependencies already installed!
)
echo.

echo 🚀 Starting backend server...
echo.
cd app
python run.py
if errorlevel 1 (
    echo.
    echo ❌ Failed to start server!
    echo.
    echo 💡 Check SETUP_VENV.md for troubleshooting
    pause
    exit /b 1
)

:end
