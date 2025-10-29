# 🎯 What to Expect - Testing Checklist

## Before You Start

### ✅ Prerequisites
- [ ] Backend is running in PowerShell window
- [ ] Frontend is open in browser (`index-new.html`)
- [ ] You pressed **Ctrl + Shift + R** to bypass cache
- [ ] You opened DevTools (F12) → Console tab
- [ ] You're logged in as `demo@greencompute.com`

---

## 🧪 Feature 1: Optimal Scheduler (Already Working ✅)

### What You'll See in Console:
```
[Schedule] Function called, event: SubmitEvent
[Schedule] Form submission prevented
[Schedule] Form values: {jobSize: 50, location: "Noida/Delhi", ...}
[Schedule] Converted values: {location: "noida-delhi", modelType: "standard"}
POST http://localhost:5000/schedule 200 OK
```

### What You'll See on Page:
```
╔═══════════════════════════════════════╗
║  ✅ Optimal Schedule Found!           ║
╠═══════════════════════════════════════╣
║  Best Time to Run: 14:00              ║
║  Current Emissions: 52.3 kg CO₂       ║
║  Optimal Emissions: 43.8 kg CO₂       ║
║  Savings: 8.5 kg CO₂ (16.2%)          ║
╚═══════════════════════════════════════╝

Popup: "🌱 You're finally on the journey 
        to make the Earth green!"
```

### Top Stats Update:
```
Before: 342.7 kg CO₂ Saved
After:  351.2 kg CO₂ Saved  (+8.5) ✅

Before: 0 Tasks Optimized
After:  1 Tasks Optimized  (+1) ✅

Before: 16 Trees Planted
After:  16 Trees Planted  (8.5/21 < 1, no change yet)
```

---

## 🤖 Feature 2: ML Model Optimizer (Now Fixed!)

### Input Example:
```
Dataset Size: 5.2 GB
Data Type: Image
Use Case: Production
Accuracy: 90%
```

### What You Should See in Console:
```
✅ GOOD OUTPUT:
[Optimizer] Function called
[Optimizer] Form values: {datasetSize: 5.2, dataType: "image", useCase: "production", accuracyReq: 0.9}
[Optimizer] Sending request to: http://localhost:5000/optimizer/recommend
[Optimizer] Response status: 200
[Optimizer] Response data: {status: "success", recommendation: {...}, impact: {...}}
[Optimizer] Received data: {status: "success", ...}
```

```
❌ BAD OUTPUT (Send me this if you see it):
[Optimizer] Exception: TypeError: Cannot read property 'model_type' of undefined
  OR
[Optimizer] Response status: 401
[Optimizer] Response data: {status: "error", message: "Invalid session"}
  OR
Failed to connect to server
```

### What You Should See on Page:
```
╔═══════════════════════════════════════════════════╗
║  🤖 Recommended Model: QUANTIZED                  ║
╠═══════════════════════════════════════════════════╣
║  Energy Efficiency: 15.6 kWh                      ║
║  Accuracy Tradeoff: 95%                           ║
║  Annual CO₂ Savings: 5694.0 kg                    ║
║  Trees Equivalent: 271                            ║
╠═══════════════════════════════════════════════════╣
║  💡 Why QUANTIZED?                                ║
║  Compressed model, lowest carbon footprint        ║
║  ⚡ 50% less carbon vs standard model             ║
╠═══════════════════════════════════════════════════╣
║  🎯 Best For:                                     ║
║  • large datasets                                 ║
║  • inference-heavy                                ║
║  • production                                     ║
╚═══════════════════════════════════════════════════╝

Popup: "🎯 Almost there! Every optimized 
        model counts!"
```

### If It Shows Error:
```
❌ Card showing:
"⚠️ No suitable model found for your requirements."

This means:
- All models failed accuracy requirement check
- Try lowering accuracy to 80% or 85%
```

---

## 📊 Feature 3: Compare Models (Now Fixed!)

### Input Example:
```
Job Size: 50 GPU hours
Location: Noida/Delhi
Number of Tasks: 3
```

### What You Should See in Console:
```
✅ GOOD OUTPUT:
[Compare] Function called
[Compare] Form values (before conversion): {jobSize: 50, location: "Noida/Delhi", tasks: 3}
[Compare] Converted location: noida-delhi
[Compare] Sending request to: http://localhost:5000/optimizer/compare
[Compare] Response status: 200
[Compare] Response data: {status: "success", comparison: {comparisons: [...], savings: {...}}}
[Compare] Received data: {status: "success", ...}
```

```
❌ BAD OUTPUT (Send me this if you see it):
[Compare] Exception: TypeError: Cannot read property 'comparisons' of undefined
  OR
[Compare] Response status: 500
[Compare] Response data: {status: "error", message: "..."}
```

### What You Should See on Page:
```
╔═══════════════════════════════════════════════════╗
║  📊 Model Comparison Results                      ║
╠═══════════════════════════════════════════════════╣
║  ┌─────────────────────────────────────────────┐  ║
║  │ QUANTIZED ⭐ BEST CHOICE                    │  ║
║  │ Optimized for maximum efficiency            │  ║
║  │ 24.5 kg CO₂                                 │  ║
║  │ -50.0% emissions                            │  ║
║  │ Accuracy: 95%                               │  ║
║  └─────────────────────────────────────────────┘  ║
║                                                    ║
║  ┌─────────────────────────────────────────────┐  ║
║  │ EFFICIENT                                   │  ║
║  │ Balanced approach with good efficiency      │  ║
║  │ 36.8 kg CO₂                                 │  ║
║  │ -25.0% emissions                            │  ║
║  │ Accuracy: 98%                               │  ║
║  └─────────────────────────────────────────────┘  ║
║                                                    ║
║  ┌─────────────────────────────────────────────┐  ║
║  │ STANDARD                                    │  ║
║  │ Full precision model with highest accuracy  │  ║
║  │ 49.0 kg CO₂                                 │  ║
║  │ Accuracy: 100%                              │  ║
║  └─────────────────────────────────────────────┘  ║
╠═══════════════════════════════════════════════════╣
║  🌍 By choosing QUANTIZED, you can save:          ║
║                                                    ║
║  Carbon Saved: 24.5 kg CO₂                        ║
║  Savings Percentage: 50.0%                        ║
║  🌳 Trees Equivalent: 1                           ║
║  🚗 Car Days Off Road: 2                          ║
╚═══════════════════════════════════════════════════╝

Popup: "🎯 Almost there! You're making 
        data-driven green decisions!"
```

### Top Stats Update:
```
Before: 351.2 kg CO₂ Saved
After:  375.7 kg CO₂ Saved  (+24.5) ✅

Trees: 17 → 17 (375.7/21 = 17.9, rounded down)
```

### If It Shows Error:
```
❌ Card showing:
"⚠️ No comparison data available."

This means:
- Backend returned empty comparisons array
- Check backend console for Python errors
- Check if carbon_model.pkl file exists
```

---

## 🔍 Debugging Checklist

### Console Output Analysis

#### ✅ Everything Working:
```
[Schedule] Function called
[Schedule] Response status: 200
[Optimizer] Function called
[Optimizer] Response status: 200
[Compare] Function called
[Compare] Response status: 200
```

#### ❌ Session Expired:
```
[Optimizer] Response status: 401
[Optimizer] Response data: {message: "Invalid session"}

FIX: Logout and login again
```

#### ❌ Backend Not Running:
```
[Optimizer] Exception: TypeError: Failed to fetch

FIX: Check if backend PowerShell window is still open
     Run: python app/run.py
```

#### ❌ Cache Issue:
```
[Optimizer] Function called
(but old code runs with wrong variable names)

FIX: Press Ctrl+Shift+R multiple times
     Or clear browser cache completely
```

#### ❌ Model File Missing:
```
Backend Console:
FileNotFoundError: [Errno 2] No such file or directory: 
'...\\data\\carbon_model.pkl'

FIX: Run: python app/train_model_fast.py
```

---

## 📊 Network Tab Inspection

### Open Network Tab (F12 → Network)
Filter by: `Fetch/XHR`

### Successful Request:
```
Name: recommend
Status: 200
Method: POST
Type: xhr
Size: 1.2 KB

Headers:
  Authorization: Bearer eyJ0eXAi...
  Content-Type: application/json

Request Payload:
  {dataset_size: 5.2, data_type: "image", ...}

Response:
  {
    "status": "success",
    "recommendation": {
      "best_model": {
        "model_type": "quantized",
        ...
      }
    },
    "impact": {...}
  }
```

### Failed Request (401):
```
Name: recommend
Status: 401
Method: POST

Response:
  {
    "status": "error",
    "message": "Invalid session"
  }

FIX: Login again
```

### Failed Request (500):
```
Name: recommend
Status: 500
Method: POST

Response:
  {
    "status": "error",
    "message": "name 'MODEL_PATH' is not defined"
  }

FIX: Check backend console for full Python error
     This is a backend code issue
```

---

## 🎯 Success Indicators

### All Green Lights ✅:
1. ✅ Console shows `Response status: 200` for all features
2. ✅ Results cards appear below each form
3. ✅ Motivational popups show with correct messages
4. ✅ Top stats increase when you use features
5. ✅ No red errors in browser console
6. ✅ No Python errors in backend console

### Partial Success 🟡:
1. ✅ Scheduler works
2. ❌ Optimizer shows "No suitable model"
   - Try different inputs (lower accuracy requirement)
3. ❌ Compare shows "No comparison data"
   - Check backend console for errors

### Total Failure ❌:
1. ❌ All features show "Failed to connect to server"
   - Backend is not running!
2. ❌ All features show "Invalid session"
   - Session expired, login again
3. ❌ Page reloads when you click buttons
   - Cache issue! Press Ctrl+Shift+R

---

## 📱 What to Send Me If It Doesn't Work

### 1. Browser Console Output:
```
Press F12 → Console tab
Copy everything from:
[Optimizer] Function called
...to...
[Optimizer] Exception: ...
```

### 2. Network Tab Response:
```
Press F12 → Network tab
Click on the failed request
Copy from Response tab
```

### 3. Backend Console Output:
```
From PowerShell window where backend runs
Copy the Python error traceback (red text)
```

### 4. Test Results:
```
Optimizer:
- Clicked button: YES
- Results appeared: NO
- Console error: [paste error here]

Compare:
- Clicked button: YES
- Results appeared: NO
- Backend response: [paste response here]
```

---

## ⏱️ Expected Timing

### Normal Operation:
```
Click button → Loading spinner appears → Results in 0.5-2 seconds
```

### Slow (but normal):
```
First request after backend restart → 3-5 seconds (ML model loading)
Subsequent requests → <1 second
```

### Too Slow (problem):
```
>10 seconds → Check backend console for errors
Infinite loading → Check Network tab for failed request
```

---

## 🎉 Final Verification

After testing all 3 features, you should have:

### In Browser:
- ✅ 3 result cards visible on page
- ✅ 3 motivational popups seen
- ✅ Top stats increased (carbon, tasks, trees)
- ✅ Console shows all 200 responses
- ✅ No red errors

### In Backend Console:
```
POST /schedule HTTP/1.1" 200 -
POST /optimizer/recommend HTTP/1.1" 200 -
POST /optimizer/compare HTTP/1.1" 200 -
```

### In users.json File:
```json
{
  "demo@greencompute.com": {
    "carbon_saved": 384.2,  ← Increased!
    "tasks_scheduled": 2     ← Increased!
  }
}
```

### After Logout/Login:
- ✅ Stats are the SAME (384.2 kg, 2 tasks)
- ✅ NOT reset to zero!

---

## 🚀 You're Done When:

```
✅ Scheduler: Results shown, stats updated
✅ Optimizer: Model recommended with details
✅ Compare: Three models compared with impact
✅ All popups appeared with correct messages
✅ Stats persisted across logout/login
✅ No console errors
```

**If all ✅, you have a fully working sustainable computing platform! 🎉**

If any ❌, send me the console/network output and I'll help debug! 🔧
