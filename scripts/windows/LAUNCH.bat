@echo off
COLOR 0A
echo ============================================================
echo        🌍 GreenCompute - Sustainable AI Platform 🌍        
echo ============================================================
echo.

echo 🔍 Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.8+
    pause
    exit
)
echo ✅ Python found!
echo.

echo 📦 Installing dependencies...
pip install Flask==3.0.0 Flask-CORS==4.0.0 pandas==2.1.4 scikit-learn==1.3.2 joblib==1.3.2 numpy==1.26.2 --quiet
echo ✅ Dependencies installed!
echo.

echo 🚀 Starting backend server...
cd app
start /B python run.py
timeout /t 3 /nobreak >nul
cd ..
echo ✅ Backend running at http://localhost:5000
echo.

echo 🌐 Opening frontend...
start frontend\public\index-new.html
echo ✅ Frontend opened!
echo.

echo ============================================================
echo                   ✨ READY TO USE! ✨                      
echo ============================================================
echo.
echo 🧪 Demo Account:
echo    Email:    demo@greencompute.com
echo    Password: demo123
echo.
echo 🌍 Help organizations go sustainable! 💚
echo.
echo Press any key to exit...
pause >nul
