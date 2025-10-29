# 🚀 Quick Start Guide

## Your ML Code Explained (Simple Version)

### **What Your Colab Code Does:**

Your code is a **Machine Learning system** that:
1. **Predicts** how much CO2 emissions a computing workload will produce
2. **Recommends** the best time to run the workload (when renewable energy is high)
3. **Suggests** the best location (Noida/Mumbai/Bengaluru) and model type to minimize emissions

### **Key Concepts:**

- **Carbon Intensity**: How "dirty" the electricity is (gCO2/kWh)
  - Noida: 750 (coal-heavy)
  - Mumbai: 700
  - Bengaluru: 650 (cleaner)

- **Renewable Fraction**: % of solar/wind in the grid
  - Low at night: ~10%
  - High at noon: ~40-50% (solar peak)

- **Job Size**: How big your computing task is (GPU hours)

- **Model Types**: 
  - Standard: 2.0 kWh per unit (normal)
  - Efficient: 1.5 kWh per unit (optimized)
  - Quantized: 1.0 kWh per unit (compressed, fastest)

---

## 🔗 Integration Flow (How Everything Connects)

```
┌──────────────────────────────────────────────────────────────┐
│ 1. GOOGLE COLAB (You run this once)                         │
│    • Trains ML model with Indian grid data                  │
│    • Downloads: noida_carbon_workload_model.pkl             │
└──────────────────────┬───────────────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────────────┐
│ 2. YOUR COMPUTER (Backend - Flask)                          │
│    • Loads the .pkl model                                   │
│    • Creates API endpoints (/predict, /schedule, /optimize) │
│    • Runs on: http://localhost:5000                         │
└──────────────────────┬───────────────────────────────────────┘
                       │
                       ▼ (HTTP requests - JSON)
┌──────────────────────────────────────────────────────────────┐
│ 3. WEB BROWSER (Frontend - HTML/JavaScript)                 │
│    • Beautiful web interface                                │
│    • Forms to input job details                             │
│    • Shows predictions and recommendations                  │
│    • Runs on: http://localhost:3000                         │
└──────────────────────────────────────────────────────────────┘
```

---

## 📥 Step-by-Step: From Colab to Working Website

### **Step 1: Download Model from Colab**

After running your Colab notebook, you'll see download links at the bottom.

Download these 2 files:
- ✅ `noida_carbon_workload_model.pkl` (the trained brain)
- ✅ `noida_carbon_workload_dataset.csv` (the training data)

### **Step 2: Put Files in Project**

```powershell
# Open PowerShell and navigate to your project
cd "d:\github projects\noida_carbon_project"

# Copy the downloaded files (change path to your Downloads folder)
Copy-Item "$env:USERPROFILE\Downloads\noida_carbon_workload_model.pkl" -Destination ".\model\"
Copy-Item "$env:USERPROFILE\Downloads\noida_carbon_workload_dataset.csv" -Destination ".\model\"

# Verify files are there
ls model\
```

You should see:
```
model/
├── noida_carbon_workload_model.pkl  ← Your ML model
└── noida_carbon_workload_dataset.csv ← Training data
```

### **Step 3: Install Python Packages**

```powershell
# Install all dependencies
pip install -r requirements.txt
```

Wait for installation to complete (~2 minutes).

### **Step 4: Start the Backend (API Server)**

```powershell
# Run Flask
python run.py
```

✅ **Success looks like:**
```
Model loaded successfully from d:\github projects\noida_carbon_project\model\noida_carbon_workload_model.pkl
 * Running on http://0.0.0.0:5000
 * Running on http://127.0.0.1:5000
```

**Keep this terminal open!**

### **Step 5: Test the API**

Open a **new PowerShell window** and test:

```powershell
# Test health check
Invoke-RestMethod -Uri "http://localhost:5000/"
```

Should return:
```
status  : success
message : Noida Carbon Workload API is running
```

### **Step 6: Open the Website**

**Option 1 - Simple (just double-click):**
```powershell
# Navigate to frontend folder
cd "d:\github projects\noida_carbon_project\frontend\public"

# Open in browser
start index.html
```

**Option 2 - With live-server (better):**
```powershell
# Install live-server (one-time)
npm install -g live-server

# Start frontend
cd "d:\github projects\noida_carbon_project\frontend\public"
live-server --port=3000
```

Browser opens automatically at: http://localhost:3000

---

## 🧪 Test Everything Works

### **Test 1: Carbon Prediction**

In the web interface:
1. Fill in the form:
   - Job Size: `50`
   - Location: `Noida/Delhi`
   - Model Type: `Standard`
   - Tasks: `3`
2. Click "Predict Carbon Footprint"
3. Should see result like: `234.56 kg CO2e`

### **Test 2: Schedule Optimization**

1. Fill in schedule form:
   - Job Size: `50`
   - Location: `Noida/Delhi`
   - Flexibility: `24` hours
2. Click "Find Optimal Schedule"
3. Should show best time to run (usually 10-16 for solar)

### **Test 3: Location Optimizer**

1. Fill in optimizer form:
   - Job Size: `50`
   - Tasks: `3`
2. Click "Get Recommendations"
3. Shows best combo (usually Bengaluru + Quantized)

---

## 📊 What Each Feature Does

### **From Your Colab Code:**

| Colab Function | What It Does | Used In Frontend |
|----------------|--------------|------------------|
| `train_and_eval()` | Trains the model | No - only run once in Colab |
| `predict_carbon_footprint()` | Single prediction | Yes - `/predict` endpoint |
| `demonstrate_scheduling_benefits()` | Shows savings from scheduling | Yes - `/schedule` endpoint |
| `multi_org_recommendation()` | Best location/model combo | Yes - `/optimize` endpoint |

### **Backend Files (Flask):**

| File | Purpose |
|------|---------|
| `app/models/carbon_model.py` | Loads .pkl model, makes predictions |
| `app/routes/main.py` | API endpoints (receives requests, returns JSON) |
| `run.py` | Starts the server |

### **Frontend Files (Web UI):**

| File | Purpose |
|------|---------|
| `index.html` | The webpage with forms |
| `App.js` | Handles form submissions, displays results |
| `api.js` | Sends requests to Flask backend |

---

## 🔍 How a Prediction Works (Behind the Scenes)

**User enters:**
- Job Size: 50 GPU hours
- Location: Noida/Delhi
- Model: Standard
- Tasks: 3

**Frontend (api.js) sends JSON:**
```json
{
  "job_size": 50,
  "location": "noida-delhi",
  "model_type": "standard",
  "num_tasks": 3
}
```

**Backend (carbon_model.py) calculates:**
1. Current hour: 14 (2 PM)
2. Renewable fraction at 2 PM: `20 + 30 * sin(2π * (14-12)/24)` = ~35%
3. Carbon intensity: `750 * (1 - 35/100)` = 487.5 gCO2/kWh
4. Creates DataFrame with all features
5. Calls model: `prediction = model.predict(df)`
6. Result: 234.56 kg CO2e

**Backend returns JSON:**
```json
{
  "status": "success",
  "prediction": {
    "carbon_footprint": 234.56,
    "unit": "kg CO2e",
    "location": "noida-delhi",
    "renewable_fraction": 35.2
  }
}
```

**Frontend (App.js) displays:**
> Carbon Footprint: **234.56 kg CO2e**
> Location: Noida/Delhi
> Renewable Fraction: 35.2%

---

## ❓ Common Questions

### **Q: Do I need to retrain the model every time?**
**A:** No! Train once in Colab, download the `.pkl` file, and use it forever (unless you want to improve it with new data).

### **Q: Can I use this without internet?**
**A:** Yes! Everything runs locally. Only the optional real-time carbon API needs internet.

### **Q: What if I want to update the model?**
**A:** 
1. Go back to Colab
2. Modify training data or parameters
3. Run all cells
4. Download new `.pkl` file
5. Replace old file in `model/` folder
6. Restart Flask (`Ctrl+C`, then `python run.py`)

### **Q: Can I deploy this online?**
**A:** Yes! See `INTEGRATION_GUIDE.md` for deployment options (Azure, AWS, Heroku).

### **Q: Why three locations?**
**A:** Different Indian cities have different carbon intensity:
- Bengaluru: Cleanest (more hydro/solar)
- Mumbai: Medium
- Noida: Highest (coal-heavy)

The model recommends the cleanest location for your workload.

### **Q: What are the savings?**
**A:** Your Colab code shows ~10-20% carbon reduction by:
- Scheduling during solar hours (10-16)
- Using efficient model types
- Choosing cleaner locations

---

## 🛠️ Troubleshooting

### **"Model file not found"**
✅ Solution: Make sure you copied `noida_carbon_workload_model.pkl` to the `model/` folder

### **"Import flask could not be resolved"**
✅ Solution: Run `pip install -r requirements.txt`

### **"CORS error" in browser**
✅ Solution: Already fixed in code! Make sure Flask is running.

### **Frontend shows "Error: Failed to fetch"**
✅ Solution: Backend not running. Start Flask with `python run.py`

---

## 🎯 Next Steps

1. ✅ **Get it working locally** (follow steps above)
2. 📊 **Add visualizations** (charts for hourly carbon intensity)
3. 🔐 **Add user login** (save prediction history)
4. 🌐 **Deploy online** (Azure/AWS)
5. 📱 **Make mobile-friendly** (responsive design)
6. 🔄 **Real-time data** (integrate Electricity Maps API)

---

## 📚 Resources

- **Flask Docs**: https://flask.palletsprojects.com/
- **Scikit-learn**: https://scikit-learn.org/
- **Electricity Maps API**: https://api.electricitymaps.com/
- **Your Integration Guide**: See `INTEGRATION_GUIDE.md` (detailed)

---

## 🎉 You're Done!

You now have:
- ✅ ML model trained in Colab
- ✅ Backend API serving predictions
- ✅ Beautiful web interface
- ✅ Full integration working

**Access your app:**
- Backend: http://localhost:5000
- Frontend: http://localhost:3000

Enjoy your carbon-aware workload optimizer! 🌱
