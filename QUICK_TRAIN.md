# 🚀 Quick Model Training Cheat Sheet

## Train Your Model (Choose One)

### ⚡ FASTEST (2 seconds)
```bash
python app/ml_training/train_model_fast.py
```
- **Accuracy:** ~76% (good enough!)
- **Speed:** 2 seconds
- **Model:** Linear Regression

### 🎯 MOST ACCURATE (30 seconds)
```bash
python app/ml_training/train_model.py
```
- **Accuracy:** ~85% (better!)
- **Speed:** 30 seconds
- **Model:** Random Forest

### 🎬 ONE COMMAND (PowerShell)
```bash
.\scripts\powershell\TRAIN_MODEL.ps1
```
- Does everything automatically
- Shows progress
- Verifies model

---

## Re-Train on Your Data

### Step 1: Prepare CSV
```csv
job_size,schedule_hour,num_tasks,renewable_fraction,location,model_type,carbon_intensity,carbon_emissions
1000,14,50,0.3,Noida,GPT-4,450,245.5
```

### Step 2: Replace File
```
data\noida_carbon_workload_dataset.csv
```

### Step 3: Train
```bash
python app/ml_training/train_model_fast.py
```

Done! ✅

---

## Verify Model Works

```bash
python scripts\powershell\verify_model.py
```

Should show:
- ✅ Model loaded
- 📊 Accuracy: ~76%
- 💾 Size: ~2 KB

---

## Use Your Model

### Start Backend (Auto-loads model)
```bash
python app.py
```

Look for:
```
✅ ML model loaded successfully
📊 Training accuracy: 75.90%
```

### Test in Frontend
```
frontend\public\index.html
```

All 3 features use your model:
1. Find Optimal Schedule
2. Optimize with ML
3. Compare Models

---

## Model Location

```
d:\github projects\noida_carbon_project\data\carbon_model.pkl
```

This file is **automatically loaded** by:
- `app/models/carbon_model.py`
- `app/models/ml_model_optimizer.py`

**No configuration needed!** 🎉

---

## Troubleshooting

### Model not found?
```bash
# Check if exists
Test-Path "data\carbon_model.pkl"

# If False, train:
python app/ml_training/train_model_fast.py
```

### Backend not loading?
```bash
# Check logs when starting app.py
# Should see: "✅ ML model loaded successfully"
```

### Want better accuracy?
```bash
# Use Random Forest (slower but better)
python app/ml_training/train_model.py
```

---

## Quick Stats

**Your Current Model:**
- ✅ Type: Linear Regression
- ✅ Accuracy: 75.90%
- ✅ Features: 7 features
- ✅ Dataset: 10,000 samples
- ✅ Size: 1.94 KB
- ✅ Training Time: ~2 seconds

---

## Documentation

📖 **Full Guide:** `docs/guides/TRAIN_MODEL_GUIDE.md`  
📊 **Success Report:** `docs/reports/MODEL_TRAINING_SUCCESS.md`  
🔧 **Scripts:** `scripts/powershell/TRAIN_MODEL.ps1`
