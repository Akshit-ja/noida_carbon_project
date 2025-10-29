# 🧪 Testing Guide - Carbon Reduction Platform

## 🔍 Issues Fixed

### 1. **Data Persistence Clarification**
**Question:** "Should stats restart when we log in again?"

**Answer:** **NO - Stats are PERSISTENT!** ✅

Your carbon savings, tasks optimized, and trees equivalent are:
- ✅ **Saved to `data/users.json` file**
- ✅ **Loaded every time you login**
- ✅ **Accumulated across sessions**
- ✅ **Tied to your user account**

The stats will ONLY reset if:
- ❌ You delete `data/users.json` file
- ❌ You create a new account
- ❌ Backend manually resets the user data

### 2. **Optimizer & Compare Buttons Fixed**
- ✅ Fixed response structure mismatch between backend and frontend
- ✅ Added comprehensive error logging
- ✅ Fixed data extraction from nested response objects
- ✅ Updated cache-busting to `?v=OPTIMIZED`

---

## 🚀 How to Test All Features

### Step 1: Start the Application

1. **Start Backend:**
   ```powershell
   cd "d:\github projects\noida_carbon_project"
   .\venv\Scripts\activate
   python app/run.py
   ```
   
   ✅ **Expected Output:**
   ```
   ✅ All routes registered successfully!
   * Running on http://127.0.0.1:5000
   ```

2. **Open Frontend:**
   - Open `frontend/public/index-new.html` in your browser
   - **IMPORTANT:** Press `Ctrl + Shift + R` to force reload (bypass cache)

3. **Login:**
   - Email: `demo@greencompute.com`
   - Password: `demo123`

---

### Step 2: Test Feature 1 - Optimal Scheduler ✅ (Already Working)

**Purpose:** Find the best time to run jobs when carbon emissions are lowest.

1. **Fill the form:**
   - Job Size: `50` GPU hours
   - Location: `Noida/Delhi`
   - Model Type: `Standard (Full Accuracy)`
   - Flexibility: `24` hours

2. **Click "Find Optimal Schedule"**

3. **✅ Expected Results:**
   - Results should appear below the form
   - Shows: Best Time, Current Emissions, Optimal Emissions, Savings
   - Motivational popup: "🌱 You're finally on the journey to make the Earth green!"
   - **Top stats update:** Carbon Saved increases, Tasks Optimized +1, Trees Equivalent updates

4. **Check Console (F12):**
   ```
   [Schedule] Function called
   [Schedule] Form values: {jobSize: 50, location: "Noida/Delhi", ...}
   [Schedule] Converted values: {location: "noida-delhi", modelType: "standard"}
   POST http://localhost:5000/schedule 200 OK
   ```

---

### Step 3: Test Feature 2 - ML Model Optimizer 🤖

**Purpose:** Recommend the most energy-efficient ML model for your dataset.

1. **Open Browser Console (F12)** to see debug logs

2. **Fill the form:**
   - Dataset Size: `5.2` GB
   - Data Type: `Image`
   - Use Case: `Production`
   - Accuracy Requirement: `90` %

3. **Click "Get Recommendation"**

4. **✅ Expected Results:**

   **In Console:**
   ```
   [Optimizer] Function called
   [Optimizer] Form values: {datasetSize: 5.2, dataType: "image", ...}
   [Optimizer] Sending request to: http://localhost:5000/optimizer/recommend
   [Optimizer] Response status: 200
   [Optimizer] Response data: {status: "success", recommendation: {...}, ...}
   [Optimizer] Received data: {...}
   ```

   **On Page:**
   - ✅ Recommended Model card appears (e.g., "QUANTIZED")
   - ✅ Shows: Energy Efficiency, Accuracy Tradeoff, Annual CO₂ Savings, Trees Equivalent
   - ✅ "Why QUANTIZED?" explanation
   - ✅ "Best For:" list (e.g., large datasets, production)
   - ✅ Motivational popup: "🎯 Almost there! Every optimized model counts!"

5. **If it fails:**
   - Check console for error messages
   - Look at Network tab (F12) → Check if request was sent
   - Look at backend console for Python errors

---

### Step 4: Test Feature 3 - Compare Models 📊

**Purpose:** Compare all ML models side-by-side to see carbon savings.

1. **Keep Browser Console (F12) open**

2. **Fill the form:**
   - Job Size: `50` GPU hours
   - Location: `Noida/Delhi`
   - Number of Tasks: `3`

3. **Click "Compare All Models"**

4. **✅ Expected Results:**

   **In Console:**
   ```
   [Compare] Function called
   [Compare] Form values (before conversion): {jobSize: 50, location: "Noida/Delhi", tasks: 3}
   [Compare] Converted location: noida-delhi
   [Compare] Sending request to: http://localhost:5000/optimizer/compare
   [Compare] Response status: 200
   [Compare] Response data: {status: "success", comparison: {...}, ...}
   [Compare] Received data: {...}
   ```

   **On Page:**
   - ✅ Three model cards appear:
     - **QUANTIZED ⭐ BEST CHOICE** (lowest emissions)
     - **EFFICIENT** (medium emissions)
     - **STANDARD** (highest emissions)
   - ✅ Each card shows:
     - Model description
     - Carbon emissions (kg CO₂)
     - Savings percentage badge (e.g., "-50% emissions")
     - Accuracy percentage
   - ✅ Impact Stats section:
     - Carbon Saved (kg CO₂)
     - Savings Percentage
     - Trees Equivalent 🌳
     - Car Days Off Road 🚗
   - ✅ Motivational popup: "🎯 Almost there! You're making data-driven green decisions!"
   - ✅ **Top stats update:** Carbon Saved increases, Trees Equivalent updates

5. **If it fails:**
   - Check console for `[Compare] Exception:` messages
   - Check Network tab → Response body for backend errors
   - Check backend console for ML model loading errors

---

## 🔍 Debugging Checklist

### If Optimizer/Compare Don't Show Output:

1. **Check Browser Console (F12):**
   ```
   ❌ Look for: "Failed to connect to server"
   ❌ Look for: "Invalid session" or 401 errors
   ❌ Look for: JavaScript errors (red text)
   ```

2. **Check Network Tab (F12 → Network):**
   - Filter by `XHR` or `Fetch`
   - Click on the request to `/optimizer/recommend` or `/optimizer/compare`
   - **Status Code:**
     - ✅ `200 OK` - Success!
     - ❌ `401 Unauthorized` - Session expired, login again
     - ❌ `500 Internal Server Error` - Backend Python error
   - **Response Tab:** See the actual JSON returned

3. **Check Backend Console (PowerShell):**
   ```
   ❌ Look for: Python error traceback (red text)
   ❌ Look for: "POST /optimizer/recommend HTTP/1.1" 500
   ✅ Look for: "POST /optimizer/recommend HTTP/1.1" 200
   ```

4. **Common Issues:**
   - **Cache Issue:** Press `Ctrl + Shift + R` to hard refresh
   - **Session Expired:** Logout and login again
   - **Backend Not Running:** Check if `python app/run.py` is still running
   - **ML Model File Missing:** Check if `data/carbon_model.pkl` exists

---

## 📊 Data Persistence Verification

### Test: Do Stats Persist Across Sessions?

1. **Login and check current stats:**
   - Carbon Saved: `342.7 kg` (or whatever you see)
   - Tasks Optimized: `0` (or current count)
   - Trees Planted: `16` (or current count)

2. **Use the Optimal Scheduler:**
   - Schedule a job
   - **Note the NEW stats** (e.g., Carbon Saved: `350.2 kg`)

3. **Logout:**
   - Click "Logout" button

4. **Close Browser Completely**

5. **Reopen Browser and Login Again:**
   - Use same credentials: `demo@greencompute.com` / `demo123`

6. **✅ Expected Result:**
   - Stats should be **EXACTLY the same** as step 2
   - Carbon Saved: `350.2 kg` (not reset to 0!)
   - Tasks Optimized: Previous count (not reset!)

7. **Verify in File:**
   ```powershell
   notepad "d:\github projects\noida_carbon_project\data\users.json"
   ```
   
   You should see:
   ```json
   {
     "demo@greencompute.com": {
       "carbon_saved": 350.2,
       "tasks_scheduled": 1,
       ...
     }
   }
   ```

---

## 🎯 Success Criteria

### All Features Working If:

1. ✅ **Optimal Scheduler:**
   - Form submits without page reload
   - Results display correctly
   - Stats update at top
   - Motivational popup appears

2. ✅ **ML Model Optimizer:**
   - Form submits without page reload
   - Recommended model card appears
   - Shows energy efficiency, accuracy, savings, trees
   - "Why X?" explanation appears
   - Motivational popup appears

3. ✅ **Compare Models:**
   - Form submits without page reload
   - Three model comparison cards appear
   - Best model has ⭐ badge
   - Impact stats show carbon saved, trees, car days
   - Motivational popup appears
   - Top stats update

4. ✅ **Data Persistence:**
   - Stats increase when you use features
   - Stats remain the same after logout/login
   - Stats are saved in `data/users.json`

---

## 🐛 If Something Doesn't Work

### 1. Hard Refresh the Browser
Press `Ctrl + Shift + R` to bypass cache and load new JavaScript files.

### 2. Check Both Consoles
- **Browser Console (F12):** JavaScript errors
- **Backend Console (PowerShell):** Python errors

### 3. Verify Session
- If you see "Invalid session" errors, logout and login again
- Backend restarts clear in-memory sessions (but not saved data!)

### 4. Check File Exists
```powershell
Test-Path "d:\github projects\noida_carbon_project\data\carbon_model.pkl"
```
Should return `True`

### 5. Check Backend Routes
Visit: http://localhost:5000/
Should show: `{"status":"success","message":"Noida Carbon Workload API is running",...}`

---

## 📝 Test Results Template

Copy this and fill in your results:

```
=== TEST RESULTS ===

✅ Feature 1: Optimal Scheduler
   - Form submitted: YES/NO
   - Results displayed: YES/NO
   - Stats updated: YES/NO
   - Popup shown: YES/NO

✅ Feature 2: ML Model Optimizer
   - Form submitted: YES/NO
   - Results displayed: YES/NO
   - Model recommended: _______
   - Popup shown: YES/NO
   - Console errors: YES/NO

✅ Feature 3: Compare Models
   - Form submitted: YES/NO
   - Results displayed: YES/NO
   - Three models shown: YES/NO
   - Impact stats shown: YES/NO
   - Popup shown: YES/NO
   - Stats updated: YES/NO

✅ Data Persistence
   - Stats saved after logout: YES/NO
   - Stats loaded on login: YES/NO
   - users.json updated: YES/NO

Backend Console Output:
[Paste any errors here]

Browser Console Output:
[Paste any errors here]
```

---

## 🎉 Expected Final State

After testing all three features, you should see:

**Top Dashboard Stats:**
- 🌱 **342.7+ kg CO₂ Saved** (increasing with each feature use)
- 📅 **0+ Tasks Optimized** (increases with scheduler use)
- 🌳 **16+ Trees Planted Equivalent** (calculated from carbon saved)

**Motivational Messages Seen:**
- "🌱 You're finally on the journey to make the Earth green!"
- "🎯 Almost there! Every optimized model counts!"
- "🎯 Almost there! You're making data-driven green decisions!"

---

Good luck with testing! 🚀 If you encounter any issues, share the console outputs and I'll help debug further!
