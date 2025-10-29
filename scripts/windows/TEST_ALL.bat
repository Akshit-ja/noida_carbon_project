@echo off
echo ============================================================
echo   GreenCompute - Complete Testing Script
echo ============================================================
echo.

echo [1/3] Starting Backend Server...
start "GreenCompute Backend" cmd /k "cd /d "%~dp0" && .\venv\Scripts\python.exe .\app\run.py"
timeout /t 3 /nobreak >nul

echo [2/3] Opening Test Pages...
start "" "%~dp0frontend\public\test-forms.html"
timeout /t 1 /nobreak >nul

echo [3/3] Opening Main Application...
start "" "%~dp0frontend\public\index-new.html"

echo.
echo ============================================================
echo   All services started!
echo ============================================================
echo.
echo Backend: http://localhost:5000
echo Test Forms: test-forms.html (opened)
echo Main App: index-new.html (opened)
echo.
echo Press F12 in your browser to open Developer Console
echo Look for console.log messages starting with [Auth], [Dashboard]
echo.
echo Check DEBUGGING_GUIDE.md for test instructions!
echo.
pause
