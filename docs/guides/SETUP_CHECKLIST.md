# ✅ Setup Checklist

Use this checklist to set up your Noida Carbon Project from Google Colab to working website.

## 📋 Prerequisites

- [ ] Python 3.8+ installed
- [ ] pip installed
- [ ] Google Colab account (for training model)
- [ ] Text editor or VS Code
- [ ] Web browser (Chrome/Firefox/Edge)
- [ ] PowerShell or Terminal access

---

## 🎓 Step 1: Train Model in Google Colab

- [ ] Open your ML code in Google Colab
- [ ] Run all cells (Runtime → Run all)
- [ ] Wait for training to complete (~2-5 minutes)
- [ ] Check output shows:
  - [ ] "Generated Noida-tuned dataset"
  - [ ] "Noida Test MAE: ..." (around 15-25 kg CO2e)
  - [ ] "Noida Test R²: ..." (around 0.95-0.98)
  - [ ] Feature importance chart displays
  - [ ] Scheduling demo runs
  - [ ] Multi-org recommendations display
- [ ] Click download links at bottom:
  - [ ] Downloaded `noida_carbon_workload_model.pkl` (~500 KB)
  - [ ] Downloaded `noida_carbon_workload_dataset.csv` (~1-2 MB)
- [ ] Note download location (usually `Downloads` folder)

**✓ Model training complete!**

---

## 💾 Step 2: Set Up Project Files

- [ ] Navigate to project folder:
  ```powershell
  cd "d:\github projects\noida_carbon_project"
  ```

- [ ] Verify project structure exists:
  ```powershell
  ls
  ```
  Should see: `app/`, `frontend/`, `model/`, `run.py`, etc.

- [ ] Copy model files from Downloads:
  ```powershell
  Copy-Item "$env:USERPROFILE\Downloads\noida_carbon_workload_model.pkl" -Destination ".\model\"
  Copy-Item "$env:USERPROFILE\Downloads\noida_carbon_workload_dataset.csv" -Destination ".\model\"
  ```

- [ ] Verify files copied successfully:
  ```powershell
  ls model\
  ```
  Should show both `.pkl` and `.csv` files

**✓ Model files in place!**

---

## 🐍 Step 3: Install Python Dependencies

- [ ] Check Python version:
  ```powershell
  python --version
  ```
  Should be 3.8 or higher

- [ ] Install dependencies:
  ```powershell
  pip install -r requirements.txt
  ```

- [ ] Wait for installation (~2-5 minutes)

- [ ] Verify key packages installed:
  ```powershell
  pip list | Select-String -Pattern "flask|pandas|scikit|numpy"
  ```
  Should show all packages

**Common Issues:**
- If `pip` not found, try `python -m pip install -r requirements.txt`
- If permission error, try running PowerShell as Administrator
- If version conflicts, create virtual environment:
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  pip install -r requirements.txt
  ```

**✓ Dependencies installed!**

---

## 🚀 Step 4: Start the Backend

- [ ] Start Flask server:
  ```powershell
  python run.py
  ```

- [ ] Check for success message:
  ```
  Model loaded successfully from d:\github projects\noida_carbon_project\model\noida_carbon_workload_model.pkl
   * Running on http://0.0.0.0:5000
   * Running on http://127.0.0.1:5000
  ```

- [ ] **KEEP THIS TERMINAL OPEN** (backend is running)

- [ ] Open NEW PowerShell window for testing

- [ ] Test health endpoint:
  ```powershell
  Invoke-RestMethod -Uri "http://localhost:5000/"
  ```
  Should return:
  ```
  status  : success
  message : Noida Carbon Workload API is running
  ```

- [ ] Test prediction endpoint:
  ```powershell
  $body = @{job_size=50; location="noida-delhi"; model_type="standard"; num_tasks=3} | ConvertTo-Json
  Invoke-RestMethod -Uri "http://localhost:5000/predict" -Method Post -Body $body -ContentType "application/json"
  ```
  Should return prediction with `carbon_footprint` value

**Common Issues:**
- **"Model file not found"**: Check files are in `model/` folder
- **Port already in use**: Change port in `run.py` (line 9)
- **Import errors**: Re-run `pip install -r requirements.txt`

**✓ Backend running!**

---

## 🎨 Step 5: Start the Frontend

### Option A: Simple (Just Open HTML)

- [ ] Navigate to frontend:
  ```powershell
  cd "d:\github projects\noida_carbon_project\frontend\public"
  ```

- [ ] Open in browser:
  ```powershell
  start index.html
  ```

- [ ] Browser opens showing Noida Carbon Project page

**Note:** Some browsers block CORS when opening from `file://`. If forms don't work, use Option B.

### Option B: With Live Server (Recommended)

- [ ] Install live-server (one-time):
  ```powershell
  npm install -g live-server
  ```

- [ ] Navigate to frontend:
  ```powershell
  cd "d:\github projects\noida_carbon_project\frontend\public"
  ```

- [ ] Start live server:
  ```powershell
  live-server --port=3000
  ```

- [ ] Browser auto-opens at `http://localhost:3000`

- [ ] **KEEP THIS TERMINAL OPEN** (frontend is running)

**✓ Frontend running!**

---

## 🧪 Step 6: Test Complete System

### Test 1: Carbon Prediction

- [ ] In browser, scroll to "Carbon Footprint Prediction" form
- [ ] Fill in:
  - Job Size: `50`
  - Location: `Noida/Delhi`
  - Model Type: `Standard`
  - Tasks: `3`
- [ ] Click "Predict Carbon Footprint"
- [ ] Should see results:
  - [ ] Carbon Footprint: ~200-300 kg CO2e
  - [ ] Location: noida-delhi
  - [ ] Renewable Fraction: ~20-40%
  - [ ] Carbon Intensity: ~400-600 gCO2/kWh

### Test 2: Schedule Optimization

- [ ] Scroll to "Schedule Optimization" form
- [ ] Fill in:
  - Job Size: `50`
  - Location: `Noida/Delhi`
  - Model Type: `Standard`
  - Flexibility: `24` hours
- [ ] Click "Find Optimal Schedule"
- [ ] Should see:
  - [ ] Current hour vs. Optimal hour
  - [ ] Emissions comparison
  - [ ] Savings percentage (~10-20%)
  - [ ] Tip about solar hours (10-16)

### Test 3: Location Optimizer

- [ ] Scroll to "Location & Model Optimizer" form
- [ ] Fill in:
  - Job Size: `50`
  - Tasks: `3`
- [ ] Click "Get Recommendations"
- [ ] Should see:
  - [ ] Best recommendation (usually Bengaluru + Quantized)
  - [ ] Top 5 options ranked by emissions
  - [ ] Emission values for each combo

**✓ All features working!**

---

## 📊 Step 7: Understand the Results

### Typical Values You Should See:

**Carbon Footprint (for 50 GPU-hour job):**
- Standard model in Noida at peak: ~300-350 kg CO2e
- Efficient model in Mumbai at noon: ~200-250 kg CO2e
- Quantized model in Bengaluru at solar peak: ~150-200 kg CO2e

**Scheduling Savings:**
- Random time: Higher emissions
- Solar hours (10-16): 15-20% lower emissions

**Location Rankings (cleanest to dirtiest):**
1. Bengaluru (650 gCO2/kWh baseline)
2. Mumbai (700 gCO2/kWh)
3. Noida/Delhi (750 gCO2/kWh)

**Model Type Rankings (most to least efficient):**
1. Quantized (1.0 kWh/unit)
2. Efficient (1.5 kWh/unit)
3. Standard (2.0 kWh/unit)

---

## 🎯 Troubleshooting Checklist

### Backend Issues

**"Model file not found"**
- [ ] Check files exist: `ls model\`
- [ ] Verify filenames match exactly: `noida_carbon_workload_model.pkl`
- [ ] Re-copy from Downloads if needed

**"Import 'flask' could not be resolved"**
- [ ] Run: `pip install -r requirements.txt`
- [ ] Check Python version: `python --version` (need 3.8+)
- [ ] Try in virtual environment

**"Port 5000 already in use"**
- [ ] Change port in `run.py` line 9 to `5001`
- [ ] Update `api.js` line 3 to match new port

### Frontend Issues

**Forms don't submit / No response**
- [ ] Check backend is running: `http://localhost:5000/`
- [ ] Check browser console (F12) for errors
- [ ] Verify API_BASE_URL in `api.js` matches backend port

**CORS error**
- [ ] Backend must be running
- [ ] Use live-server instead of opening file directly
- [ ] Check `flask-cors` is installed

**Results not displaying**
- [ ] Open browser console (F12)
- [ ] Check for JavaScript errors
- [ ] Verify API returned success status

---

## 📚 Documentation Reference

After setup is complete, read these for deeper understanding:

- [ ] **QUICK_START.md** - Detailed explanations
- [ ] **INTEGRATION_GUIDE.md** - How everything connects
- [ ] **PROJECT_SUMMARY.md** - Complete technical reference
- [ ] **ARCHITECTURE_DIAGRAMS.md** - Visual architecture
- [ ] **README.md** - Project overview

---

## ✨ You're Done!

If all checkboxes are complete, you have:

- ✅ Trained ML model in Google Colab
- ✅ Downloaded and placed model files
- ✅ Installed all dependencies
- ✅ Backend API running on http://localhost:5000
- ✅ Frontend UI running on http://localhost:3000
- ✅ All three features tested and working
- ✅ Understanding of expected results

**🎉 Congratulations! Your Noida Carbon Project is fully operational!**

---

## 🚀 What's Next?

Now that it's working, you can:

1. **Customize UI**: Edit `frontend/public/index.html` (change colors, layout)
2. **Add Charts**: Integrate Chart.js for visualization
3. **Real-time Data**: Use Electricity Maps API for live carbon intensity
4. **Database**: Add SQLite to save prediction history
5. **Deploy**: Put online with Azure, Heroku, or Netlify
6. **Share**: Show to friends, professors, or potential employers!

---

## 📞 Need Help?

If you're stuck:

1. Check **QUICK_START.md** for detailed steps
2. Check **Troubleshooting** section above
3. Verify all checkboxes are complete
4. Check browser console (F12) for errors
5. Check backend terminal for error messages

Common beginner mistakes:
- ❌ Backend not running
- ❌ Model file not in correct location
- ❌ Dependencies not installed
- ❌ Wrong API URL in frontend

---

**Happy carbon-reducing! 🌱**
