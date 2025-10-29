@echo off
REM Quick Model Training - One Command Solution
cd /d "d:\github projects\noida_carbon_project"

echo.
echo ================================================
echo    FAST MODEL TRAINING
echo ================================================
echo.

REM Activate venv
call venv\Scripts\activate.bat

REM Train model
echo [1/2] Training model (takes ~2 seconds)...
python app/ml_training/train_model_fast.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Training failed!
    pause
    exit /b 1
)

echo.
echo [2/2] Verifying model...
if exist "data\carbon_model.pkl" (
    echo [OK] Model saved: data\carbon_model.pkl
) else (
    echo [ERROR] Model file not created!
    pause
    exit /b 1
)

echo.
echo ================================================
echo    TRAINING COMPLETE!
echo ================================================
echo.
echo Next: Start backend with: python app.py
echo.
pause
