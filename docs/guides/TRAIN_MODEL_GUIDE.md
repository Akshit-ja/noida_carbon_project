# 🚀 Quick Model Training Guide

## Option 1: Super Fast Training (Recommended) ⚡

**Use the existing fast training script:**

```bash
# Activate your virtual environment
cd "d:\github projects\noida_carbon_project"
.\venv\Scripts\activate

# Train model (takes ~2 seconds!)
python app/ml_training/train_model_fast.py
```

This creates `data/carbon_model.pkl` using **Linear Regression** (much faster than Random Forest).

---

## Option 2: One-Command Training 🎯

I've created a PowerShell script that does everything:

```bash
.\scripts\powershell\TRAIN_MODEL.ps1
```

This automatically:
1. ✅ Activates virtual environment
2. ✅ Runs fast training
3. ✅ Shows results
4. ✅ Confirms model is ready

---

## Option 3: High-Accuracy Training (Slower) 🌲

For better accuracy (but takes ~30 seconds):

```bash
python app/ml_training/train_model.py
```

This uses **Random Forest** with 100 trees for better predictions.

---

## Where is the Model Saved? 📁

```
d:\github projects\noida_carbon_project\data\carbon_model.pkl
```

The backend automatically loads this file from:
- `app/models/carbon_model.py` (Optimal Scheduler)
- `app/models/ml_model_optimizer.py` (ML Optimizer & Compare Models)

---

## How the Model is Used 🔄

### 1. **Optimal Scheduler** (`/api/schedule`)
```python
# app/models/carbon_model.py
model_data = joblib.load('data/carbon_model.pkl')
prediction = model.predict(features)
```

### 2. **ML Optimizer** (`/api/ml-optimize`)
```python
# app/models/ml_model_optimizer.py
model_data = joblib.load('data/carbon_model.pkl')
optimized_schedule = find_best_schedule(model)
```

### 3. **Compare Models** (`/api/compare-models`)
```python
# Uses both Linear Regression and Random Forest
# Shows accuracy comparison
```

---

## Training Your Own Dataset 📊

### Step 1: Prepare Your Data

Your CSV should have these columns:
```csv
job_size,schedule_hour,num_tasks,renewable_fraction,location,model_type,carbon_intensity,carbon_emissions
```

**Example:**
```csv
1000,14,50,0.3,Noida,GPT-4,450,245.5
2000,2,100,0.8,Mumbai,BERT,350,180.2
```

### Step 2: Replace the Dataset

```bash
# Put your CSV here:
d:\github projects\noida_carbon_project\data\noida_carbon_workload_dataset.csv
```

### Step 3: Train!

```bash
python app/ml_training/train_model_fast.py
```

That's it! Your new model is ready.

---

## Advanced: Custom Training Script 🛠️

If you want to customize the model:

```python
# app/ml_training/train_custom.py
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
import joblib

# Load your data
df = pd.read_csv('data/your_dataset.csv')

# Train with custom parameters
model = GradientBoostingRegressor(
    n_estimators=50,    # Faster than 100
    learning_rate=0.1,
    max_depth=5
)
model.fit(X, y)

# Save
joblib.dump({'model': model}, 'data/carbon_model.pkl')
```

---

## Verify Model is Loaded ✅

Check if backend is using your new model:

```bash
# Start backend
python app.py

# Check logs - should show:
# "✅ ML model loaded successfully"
# "Model accuracy: XX.XX%"
```

---

## Quick Reference 📋

| Command | Speed | Accuracy | Use Case |
|---------|-------|----------|----------|
| `train_model_fast.py` | ⚡ 2 sec | ~76% | Quick iterations |
| `train_model.py` | 🐢 30 sec | ~85% | Production |
| `TRAIN_MODEL.ps1` | ⚡ 3 sec | ~76% | One-command |

---

## Troubleshooting 🔧

### Model file not found?
```bash
# Check if file exists
Test-Path "data\carbon_model.pkl"

# If False, run training:
python app/ml_training/train_model_fast.py
```

### Backend not loading model?
```bash
# Check the logs when starting app.py
# Should see: "✅ ML model loaded successfully"
```

### Need different features?
Edit `train_model_fast.py` line 27-35 to add/remove features:
```python
feature_columns = [
    'your_feature_1',
    'your_feature_2',
    # ... add more
]
```

---

## Summary 🎯

**Fastest way to train and use your model:**

```bash
# 1. Train (2 seconds)
python app/ml_training/train_model_fast.py

# 2. Start backend (it auto-loads the .pkl)
python app.py

# 3. Use frontend - all features work!
# Open: frontend/public/index.html
```

Your model is automatically used by:
- ✅ Optimal Schedule
- ✅ ML Optimizer
- ✅ Compare Models

**No additional configuration needed!** 🎉
