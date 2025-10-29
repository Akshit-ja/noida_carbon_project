@echo off
echo.
echo ========================================
echo    RESTARTING BACKEND WITH FIX
echo ========================================
echo.
echo Stopping old backend (close the PowerShell window running backend)...
echo.
echo Press any key to start backend with Compare Models fix...
pause > nul
echo.
echo Starting backend...
cd "d:\github projects\noida_carbon_project"
call venv\Scripts\activate
python app/run.py
