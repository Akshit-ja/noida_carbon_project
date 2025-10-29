# Quick Model Training Script
# Trains ML model and saves to data/carbon_model.pkl

$projectRoot = "d:\github projects\noida_carbon_project"
Set-Location $projectRoot

Write-Host "`n╔════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                                                    ║" -ForegroundColor Cyan
Write-Host "║        FAST MODEL TRAINING                         ║" -ForegroundColor Green
Write-Host "║                                                    ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

# Check if venv exists
if (-not (Test-Path "venv\Scripts\activate.ps1")) {
    Write-Host "[ERROR] Virtual environment not found!" -ForegroundColor Red
    Write-Host "Run: python -m venv venv" -ForegroundColor Yellow
    exit 1
}

Write-Host "[1/3] Activating virtual environment..." -ForegroundColor Cyan
& "venv\Scripts\Activate.ps1"
Write-Host "   [OK] Environment activated`n" -ForegroundColor Green

Write-Host "[2/3] Training model (this takes ~2 seconds)..." -ForegroundColor Cyan
$startTime = Get-Date

# Run training script
python app/ml_training/train_model_fast.py

$endTime = Get-Date
$duration = ($endTime - $startTime).TotalSeconds

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n   [OK] Training completed in $([math]::Round($duration, 2)) seconds`n" -ForegroundColor Green
} else {
    Write-Host "`n   [ERROR] Training failed!" -ForegroundColor Red
    exit 1
}

Write-Host "[3/3] Verifying model file..." -ForegroundColor Cyan
if (Test-Path "data\carbon_model.pkl") {
    $fileSize = (Get-Item "data\carbon_model.pkl").Length / 1KB
    Write-Host "   [OK] Model saved: data\carbon_model.pkl" -ForegroundColor Green
    Write-Host "   [OK] File size: $([math]::Round($fileSize, 2)) KB`n" -ForegroundColor Green
} else {
    Write-Host "   [ERROR] Model file not created!" -ForegroundColor Red
    exit 1
}

Write-Host "╔════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║                                                    ║" -ForegroundColor Green
Write-Host "║          TRAINING COMPLETE!                        ║" -ForegroundColor White
Write-Host "║                                                    ║" -ForegroundColor Green
Write-Host "╚════════════════════════════════════════════════════╝`n" -ForegroundColor Green

Write-Host "Next Steps:" -ForegroundColor Cyan
Write-Host "   1. Start backend: python app.py" -ForegroundColor White
Write-Host "   2. Open frontend: frontend\public\index.html" -ForegroundColor White
Write-Host "   3. Test all features - model is auto-loaded!`n" -ForegroundColor White

Write-Host "Model Location:" -ForegroundColor Yellow
Write-Host "   $projectRoot\data\carbon_model.pkl`n" -ForegroundColor White

Write-Host "Done! Your ML model is ready to use.`n" -ForegroundColor Green
