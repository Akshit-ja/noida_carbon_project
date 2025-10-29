# 🔗 Integration Guide: From Google Colab to Production

## Overview

Your ML code in Google Colab trains the model. This guide shows you how to integrate it with your Flask backend and React/HTML frontend.

---

## 📋 Step-by-Step Integration Process

### **Step 1: Download Model from Google Colab**

After running your Colab notebook, download these files:

```python
# At the end of your Colab notebook, these lines download the files:
files.download(str(DATA_PATH))  # noida_carbon_workload_dataset.csv
files.download(str(MODEL_PATH))  # noida_carbon_workload_model.pkl
```

**Files you'll get:**
- `noida_carbon_workload_model.pkl` (trained Random Forest model)
- `noida_carbon_workload_dataset.csv` (training data - 10,000 samples)

---

### **Step 2: Place Model in Your Project**

1. Create the `model/` directory (already done in your project structure)
2. Copy the downloaded files:

```
noida_carbon_project/
└── model/
    ├── noida_carbon_workload_model.pkl  ← Place here
    └── noida_carbon_workload_dataset.csv ← Place here
```

**PowerShell commands:**
```powershell
# Navigate to your project
cd "d:\github projects\noida_carbon_project"

# Copy files (adjust source path to your Downloads folder)
Copy-Item "$env:USERPROFILE\Downloads\noida_carbon_workload_model.pkl" -Destination ".\model\"
Copy-Item "$env:USERPROFILE\Downloads\noida_carbon_workload_dataset.csv" -Destination ".\model\"
```

---

### **Step 3: Install Python Dependencies**

```powershell
# Install all required packages
pip install -r requirements.txt
```

**Key packages needed:**
- `Flask` - Web framework
- `flask-cors` - Cross-origin requests
- `pandas` - Data handling
- `numpy` - Numerical computing
- `scikit-learn` - ML library (must match Colab version)
- `joblib` - Model loading

---

### **Step 4: Start the Backend (Flask API)**

```powershell
# Run the Flask application
python run.py
```

**Expected output:**
```
Model loaded successfully from d:\github projects\noida_carbon_project\model\noida_carbon_workload_model.pkl
 * Running on http://0.0.0.0:5000
```

**Test the API:**
```powershell
# Open browser and visit:
http://localhost:5000/
```

You should see:
```json
{
  "status": "success",
  "message": "Noida Carbon Workload API is running"
}
```

---

### **Step 5: Start the Frontend**

**Option A: Simple (just open HTML file)**
```powershell
# Navigate to frontend
cd frontend\public

# Open in browser (Windows)
start index.html
```

**Option B: With live-server (recommended for development)**
```powershell
# Install live-server globally
npm install -g live-server

# Navigate to frontend/public
cd "d:\github projects\noida_carbon_project\frontend\public"

# Start server
live-server --port=3000
```

---

### **Step 6: Test the Integration**

#### **A. Test Prediction Endpoint**

Use PowerShell to test:
```powershell
$body = @{
    job_size = 50
    location = "noida-delhi"
    model_type = "standard"
    num_tasks = 3
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/predict" -Method Post -Body $body -ContentType "application/json"
```

**Expected response:**
```json
{
  "status": "success",
  "prediction": {
    "carbon_footprint": 234.56,
    "unit": "kg CO2e",
    "location": "noida-delhi",
    "model_type": "standard",
    "schedule_hour": 14,
    "renewable_fraction": 35.2,
    "carbon_intensity": 486.0
  }
}
```

#### **B. Test Schedule Optimization**

```powershell
$body = @{
    job_size = 50
    location = "noida-delhi"
    model_type = "standard"
    flexibility_hours = 24
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/schedule" -Method Post -Body $body -ContentType "application/json"
```

#### **C. Test Multi-Option Optimizer**

```powershell
$body = @{
    job_size = 50
    num_tasks = 3
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/optimize" -Method Post -Body $body -ContentType "application/json"
```

---

## 🔄 How Data Flows (Architecture)

```
┌─────────────────┐
│  Google Colab   │
│                 │
│  • Trains model │
│  • Downloads    │
│    .pkl file    │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────┐
│              Local Machine                              │
│                                                         │
│  ┌──────────────┐      ┌──────────────┐               │
│  │   model/     │      │   Backend    │               │
│  │              │      │   (Flask)    │               │
│  │  .pkl file ◄─┼──────┤              │               │
│  │  .csv file   │      │  • Loads     │               │
│  └──────────────┘      │    model     │               │
│                        │  • API       │               │
│                        │    endpoints │               │
│                        └──────┬───────┘               │
│                               │                        │
│                               ▼ HTTP (JSON)            │
│                        ┌──────────────┐               │
│                        │   Frontend   │               │
│                        │  (HTML/JS)   │               │
│                        │              │               │
│                        │  • Forms     │               │
│                        │  • Charts    │               │
│                        │  • Results   │               │
│                        └──────────────┘               │
└─────────────────────────────────────────────────────────┘
```

---

## 🧩 Component Responsibilities

### **1. Google Colab (Training)**
**What it does:**
- Generates/loads Noida-specific carbon intensity data
- Trains Random Forest model on 10,000 samples
- Evaluates model (MAE, RMSE, R²)
- Exports trained model as `.pkl` file

**Input features (8 total):**
- `job_size` - GPU hours
- `schedule_hour` - Hour of day (0-23)
- `org_id` - Organization ID
- `num_tasks` - Parallel tasks
- `renewable_fraction` - % renewable energy
- `carbon_intensity` - gCO2/kWh
- `location` - noida-delhi/mumbai/bengaluru
- `model_type` - standard/efficient/quantized

**Output:**
- `carbon_emissions` in kg CO2e

---

### **2. Flask Backend (API)**

**Files:**
- `app/models/carbon_model.py` - Model loading & prediction logic
- `app/routes/main.py` - API endpoints
- `run.py` - Application entry point

**Endpoints:**

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Health check |
| `/predict` | POST | Predict emissions for single workload |
| `/schedule` | POST | Find optimal scheduling time |
| `/optimize` | POST | Get best location/model combo |

**What it does:**
1. Loads the `.pkl` model using `joblib`
2. Receives JSON requests from frontend
3. Prepares features (calculates renewable_fraction, carbon_intensity)
4. Calls model.predict()
5. Returns JSON response

---

### **3. Frontend (UI)**

**Files:**
- `frontend/public/index.html` - Web interface
- `frontend/src/App.js` - Form handling & display
- `frontend/src/api.js` - API communication

**What it does:**
1. Collects user input (job size, location, etc.)
2. Sends AJAX POST request to Flask API
3. Displays results with formatting
4. Shows charts/recommendations

---

## 🛠️ Troubleshooting

### **Issue: Model file not found**
```
Error: Model file not found at d:\...\model\noida_carbon_workload_model.pkl
```

**Solution:**
1. Check file exists: `ls model\`
2. Re-download from Colab
3. Verify filename exactly matches `noida_carbon_workload_model.pkl`

---

### **Issue: CORS error in browser**
```
Access to fetch at 'http://localhost:5000/predict' from origin 'null' has been blocked by CORS policy
```

**Solution:**
Already handled in `app/__init__.py`:
```python
from flask_cors import CORS
CORS(app)  # Enables CORS for all routes
```

---

### **Issue: Feature mismatch error**
```
ValueError: Number of features don't match
```

**Solution:**
Model expects exactly these features in `carbon_model.py`:
```python
df = pd.DataFrame({
    'job_size': [job_size],
    'schedule_hour': [schedule_hour],
    'org_id': [org_id],
    'num_tasks': [num_tasks],
    'renewable_fraction': [renewable_fraction],
    'carbon_intensity': [carbon_intensity],
    'location': [location],
    'model_type': [model_type]
})
```

Make sure Colab model was trained with same features.

---

### **Issue: Scikit-learn version mismatch**
```
UserWarning: Trying to unpickle estimator trained with different sklearn version
```

**Solution:**
```powershell
# Check Colab sklearn version in notebook
import sklearn
print(sklearn.__version__)  # e.g., 1.3.2

# Install same version locally
pip install scikit-learn==1.3.2
```

---

## 📊 Understanding Model Predictions

### **Example Request:**
```json
{
  "job_size": 50,
  "location": "noida-delhi",
  "model_type": "quantized",
  "num_tasks": 3
}
```

### **What happens internally:**

1. **Frontend** sends request to `/predict`
2. **Backend** receives JSON
3. **carbon_model.py**:
   - Extracts `job_size=50`, `location=noida-delhi`, etc.
   - Calculates `schedule_hour` (current hour if not provided)
   - Calculates `renewable_fraction` using formula:
     ```python
     base_renew = 20 + 30 * sin(2π * (hour - 12) / 24)
     renewable_fraction = clip(base_renew, 0, 50)
     ```
   - Calculates `carbon_intensity`:
     ```python
     baseline = 750  # for Noida
     carbon_intensity = baseline * (1 - renewable_fraction/100)
     ```
   - Creates DataFrame with all 8 features
   - Calls `model.predict(df)`
4. **Model** returns emissions in kg CO2e
5. **Backend** formats JSON response
6. **Frontend** displays result

---

## 🚀 Production Deployment Tips

### **For Backend:**

1. **Use Gunicorn (production server)**
```powershell
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app()"
```

2. **Environment variables**
Create `.env` file:
```
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
PORT=5000
```

3. **Deploy to cloud:**
- **Azure**: App Service (Python)
- **AWS**: Elastic Beanstalk
- **Heroku**: Free tier
- **Google Cloud**: Cloud Run

---

### **For Frontend:**

1. **Build optimized version**
```powershell
# If using React (future upgrade)
npm run build
```

2. **Update API URL** in `api.js`:
```javascript
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';
```

3. **Deploy frontend:**
- **Netlify** - Free static hosting
- **Vercel** - Free with auto-deploy
- **GitHub Pages** - Free for public repos
- **Azure Static Web Apps** - Free tier

---

## 📈 Extending the System

### **Add Real-Time Carbon Intensity**

Your Colab code has `fetch_real_carbon_intensity_for_noida()`. To use it:

1. Update `carbon_model.py`:
```python
import requests

def get_live_carbon_intensity(location):
    url = "https://api.electricitymaps.com/free/v3/forecast?zone=IN-UP"
    response = requests.get(url)
    if response.ok:
        data = response.json()
        # Parse and return real intensity
    return 750  # fallback
```

2. Use in predictions instead of calculated values

---

### **Add Database for History**

```python
# In extensions.py
from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

# Model for predictions
class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime)
    job_size = db.Column(db.Float)
    emission = db.Column(db.Float)
    # ...
```

---

### **Add User Authentication**

```python
from flask_login import LoginManager
login_manager = LoginManager()
```

---

## ✅ Checklist for Going Live

- [ ] Model files in `model/` folder
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Flask runs without errors (`python run.py`)
- [ ] All 3 endpoints work (`/predict`, `/schedule`, `/optimize`)
- [ ] Frontend connects to backend (CORS enabled)
- [ ] Test with real data
- [ ] Add error handling
- [ ] Set up logging
- [ ] Configure production settings
- [ ] Deploy to cloud platform
- [ ] Set up monitoring

---

## 🎯 Quick Reference

**Start development:**
```powershell
# Terminal 1: Backend
python run.py

# Terminal 2: Frontend
cd frontend\public
live-server --port=3000
```

**Access URLs:**
- Backend API: http://localhost:5000
- Frontend: http://localhost:3000

**Re-train model:**
1. Update Colab notebook
2. Run all cells
3. Download new `.pkl` file
4. Replace in `model/` folder
5. Restart Flask (`Ctrl+C`, `python run.py`)

---

That's it! Your ML model from Colab is now integrated with a full-stack web application! 🎉
