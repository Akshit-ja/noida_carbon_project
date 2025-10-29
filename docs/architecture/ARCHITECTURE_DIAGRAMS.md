# 🎨 Architecture Diagrams

## System Overview

```
╔════════════════════════════════════════════════════════════════════╗
║                         USER'S BROWSER                             ║
║                    http://localhost:3000                           ║
╠════════════════════════════════════════════════════════════════════╣
║                                                                    ║
║  ┌──────────────────────────────────────────────────────────────┐ ║
║  │                     WEB INTERFACE                            │ ║
║  │                                                              │ ║
║  │  [Job Size: 50    ]  [Location: Noida ▼]                   │ ║
║  │  [Tasks: 3        ]  [Model: Standard ▼]                    │ ║
║  │                                                              │ ║
║  │              [ Predict Carbon Footprint ]                    │ ║
║  │                                                              │ ║
║  │  Result: 234.56 kg CO2e                                     │ ║
║  └──────────────────────────────────────────────────────────────┘ ║
║                              │                                    ║
║                              │ AJAX POST                         ║
║                              ▼                                    ║
╚════════════════════════════════════════════════════════════════════╝
                               │
                               │ HTTP JSON
                               │ {"job_size": 50, ...}
                               ▼
╔════════════════════════════════════════════════════════════════════╗
║                      FLASK API SERVER                              ║
║                   http://localhost:5000                            ║
╠════════════════════════════════════════════════════════════════════╣
║                                                                    ║
║  ┌──────────────────────────────────────────────────────────────┐ ║
║  │  app/routes/main.py                                          │ ║
║  │                                                              │ ║
║  │  @app.route('/predict', methods=['POST'])                   │ ║
║  │  def predict():                                             │ ║
║  │      data = request.get_json()                              │ ║
║  │      prediction = predict_carbon_footprint(data)            │ ║
║  │      return jsonify(prediction)                             │ ║
║  └──────────────────────────────────────────────────────────────┘ ║
║                              │                                    ║
║                              │ Function call                      ║
║                              ▼                                    ║
║  ┌──────────────────────────────────────────────────────────────┐ ║
║  │  app/models/carbon_model.py                                  │ ║
║  │                                                              │ ║
║  │  def predict_carbon_footprint(data):                        │ ║
║  │      model = load_model()        ← Loads .pkl               │ ║
║  │      df = prepare_features(data) ← Makes DataFrame          │ ║
║  │      result = model.predict(df)  ← ML prediction            │ ║
║  │      return result                                           │ ║
║  └──────────────────────────────────────────────────────────────┘ ║
║                              │                                    ║
║                              │ Reads file                         ║
║                              ▼                                    ║
╚════════════════════════════════════════════════════════════════════╝
                               │
                               │ joblib.load()
                               ▼
╔════════════════════════════════════════════════════════════════════╗
║                        FILE SYSTEM                                 ║
╠════════════════════════════════════════════════════════════════════╣
║                                                                    ║
║  model/                                                           ║
║  ├── noida_carbon_workload_model.pkl  ← Random Forest Model      ║
║  └── noida_carbon_workload_dataset.csv ← Training Data           ║
║                                                                    ║
║  (Downloaded from Google Colab)                                   ║
╚════════════════════════════════════════════════════════════════════╝
```

---

## Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│ 1. USER INPUT                                                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│   Job Size: 50 GPU hours                                          │
│   Location: Noida/Delhi                                           │
│   Model Type: Standard                                            │
│   Tasks: 3                                                        │
│                                                                     │
└───────────────────────────┬─────────────────────────────────────────┘
                            │
                            │ JavaScript collects form data
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│ 2. FRONTEND (api.js)                                               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│   const data = {                                                   │
│       job_size: 50,                                                │
│       location: "noida-delhi",                                     │
│       model_type: "standard",                                      │
│       num_tasks: 3                                                 │
│   };                                                               │
│                                                                     │
│   fetch('http://localhost:5000/predict', {                        │
│       method: 'POST',                                              │
│       body: JSON.stringify(data)                                   │
│   })                                                               │
│                                                                     │
└───────────────────────────┬─────────────────────────────────────────┘
                            │
                            │ HTTP POST Request
                            │ Content-Type: application/json
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│ 3. BACKEND (Flask)                                                 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│   Route: /predict                                                  │
│   Method: POST                                                     │
│                                                                     │
│   Receives: {"job_size": 50, "location": "noida-delhi", ...}      │
│                                                                     │
└───────────────────────────┬─────────────────────────────────────────┘
                            │
                            │ Call prediction function
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│ 4. ML MODEL LOGIC (carbon_model.py)                               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│   Step 1: Get current hour                                        │
│       schedule_hour = 14 (2 PM)                                    │
│                                                                     │
│   Step 2: Calculate renewable fraction                             │
│       base = 20 + 30 * sin(2π * (14-12)/24)                       │
│       renewable_fraction = 35.2%                                   │
│                                                                     │
│   Step 3: Calculate carbon intensity                               │
│       baseline = 750 (Noida)                                       │
│       carbon_intensity = 750 * (1 - 35.2/100)                     │
│       carbon_intensity = 486 gCO2/kWh                             │
│                                                                     │
│   Step 4: Create DataFrame                                         │
│       ┌────────────┬──────────┬─────────┬───────────┬──────┐      │
│       │ job_size   │ location │ model_  │ renewable │ ...  │      │
│       │            │          │ type    │ _fraction │      │      │
│       ├────────────┼──────────┼─────────┼───────────┼──────┤      │
│       │ 50         │ noida-   │ standard│ 35.2      │ ...  │      │
│       │            │ delhi    │         │           │      │      │
│       └────────────┴──────────┴─────────┴───────────┴──────┘      │
│                                                                     │
│   Step 5: Load model & predict                                     │
│       model = joblib.load('model.pkl')                            │
│       prediction = model.predict(df)                               │
│       result = 234.56 kg CO2e                                     │
│                                                                     │
└───────────────────────────┬─────────────────────────────────────────┘
                            │
                            │ Return result
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│ 5. BACKEND RESPONSE                                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│   {                                                                │
│       "status": "success",                                         │
│       "prediction": {                                              │
│           "carbon_footprint": 234.56,                             │
│           "unit": "kg CO2e",                                      │
│           "location": "noida-delhi",                              │
│           "renewable_fraction": 35.2,                             │
│           "carbon_intensity": 486                                 │
│       }                                                            │
│   }                                                                │
│                                                                     │
└───────────────────────────┬─────────────────────────────────────────┘
                            │
                            │ HTTP Response
                            │ Status: 200 OK
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│ 6. FRONTEND DISPLAY (App.js)                                      │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│   Parses JSON response and displays:                              │
│                                                                     │
│   ╔═══════════════════════════════════════════════════════╗       │
│   ║ 📊 Prediction Results                                 ║       │
│   ╠═══════════════════════════════════════════════════════╣       │
│   ║                                                       ║       │
│   ║ Carbon Footprint: 234.56 kg CO2e                     ║       │
│   ║ Location: noida-delhi                                ║       │
│   ║ Renewable Fraction: 35.2%                            ║       │
│   ║ Carbon Intensity: 486 gCO2/kWh                       ║       │
│   ║                                                       ║       │
│   ╚═══════════════════════════════════════════════════════╝       │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Component Interaction Map

```
┌──────────────────────────────────────────────────────────────────────┐
│                        GOOGLE COLAB                                  │
│                    (One-time training)                               │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Your ML Code:                                                      │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │ 1. Load/Generate Data (10,000 samples)                     │    │
│  │    • Noida grid parameters                                 │    │
│  │    • Renewable patterns                                    │    │
│  │    • Location variations                                   │    │
│  └────────────────────────────────────────────────────────────┘    │
│                            ▼                                        │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │ 2. Train Random Forest Model                               │    │
│  │    • n_estimators=350                                      │    │
│  │    • 8 features → 1 output (carbon_emissions)              │    │
│  │    • R² score: ~0.95-0.98                                 │    │
│  └────────────────────────────────────────────────────────────┘    │
│                            ▼                                        │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │ 3. Export Model                                            │    │
│  │    • files.download('model.pkl')                           │    │
│  │    • files.download('dataset.csv')                         │    │
│  └────────────────────────────────────────────────────────────┘    │
│                            │                                        │
└────────────────────────────┼────────────────────────────────────────┘
                             │ Download to local machine
                             ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      LOCAL DEVELOPMENT                               │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌───────────────────┐                 ┌─────────────────────┐     │
│  │   model/          │                 │   app/              │     │
│  │                   │                 │                     │     │
│  │  model.pkl ◄──────┼─────load()──────┤  carbon_model.py    │     │
│  │  dataset.csv      │   joblib        │                     │     │
│  │                   │                 │  • load_model()     │     │
│  │ (From Colab)      │                 │  • predict()        │     │
│  └───────────────────┘                 │  • optimize()       │     │
│                                        └──────────┬──────────┘     │
│                                                   │                 │
│                                                   │ called by       │
│                                                   ▼                 │
│                                        ┌─────────────────────┐     │
│                                        │  app/routes/        │     │
│  ┌───────────────────┐                │                     │     │
│  │   Frontend        │◄───JSON────────┤  main.py            │     │
│  │                   │                 │                     │     │
│  │  index.html       │                 │  • /predict         │     │
│  │  App.js           │──POST request──►│  • /schedule        │     │
│  │  api.js           │                 │  • /optimize        │     │
│  │                   │                 │                     │     │
│  │ (Browser)         │                 │ (Flask Server)      │     │
│  └───────────────────┘                 └─────────────────────┘     │
│         :3000                                   :5000               │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

---

## File Dependency Graph

```
run.py (Entry point)
  │
  ├── Imports app/__init__.py
  │     │
  │     ├── Creates Flask app
  │     ├── Loads config.py
  │     └── Registers app/routes/main.py
  │           │
  │           ├── Imports app/models/carbon_model.py
  │           │     │
  │           │     ├── Uses joblib (to load .pkl)
  │           │     ├── Uses pandas (for DataFrames)
  │           │     ├── Uses numpy (for calculations)
  │           │     └── Reads model/noida_carbon_workload_model.pkl
  │           │
  │           └── Imports app/services/scheduler.py
  │
  └── Runs Flask server on port 5000


frontend/public/index.html (Web page)
  │
  ├── Loads frontend/src/api.js
  │     │
  │     ├── fetch() → Calls Flask API
  │     └── Returns JSON responses
  │
  └── Loads frontend/src/App.js
        │
        ├── Uses api.js functions
        ├── Handles form submissions
        └── Displays results in HTML
```

---

## Request-Response Cycle

```
USER ACTION: Click "Predict Carbon Footprint"
│
├─► STEP 1: Form Submission (index.html)
│   • User fills: job_size=50, location="noida-delhi"
│   • Event listener triggers on submit
│
├─► STEP 2: JavaScript Handler (App.js, line 8)
│   • Collects form data into object
│   • Validates input
│   • Calls predictCarbonFootprint(data)
│
├─► STEP 3: API Request (api.js, line 26)
│   • fetch('http://localhost:5000/predict', {
│       method: 'POST',
│       body: JSON.stringify(data)
│     })
│   • Sends HTTP request
│
├─► STEP 4: Flask Receives (main.py, line 18)
│   • @main_bp.route('/predict', methods=['POST'])
│   • data = request.get_json()
│   • Validates input
│
├─► STEP 5: Model Prediction (carbon_model.py, line 67)
│   • Load model from .pkl
│   • Calculate renewable_fraction
│   • Calculate carbon_intensity
│   • Create DataFrame
│   • prediction = model.predict(df)
│
├─► STEP 6: Flask Response (main.py, line 48)
│   • return jsonify({
│       'status': 'success',
│       'prediction': prediction
│     })
│
├─► STEP 7: JavaScript Receives (api.js, line 18)
│   • response.json() parses JSON
│   • Returns data to caller
│
└─► STEP 8: Display Results (App.js, line 32)
    • resultsDiv.innerHTML = `<div>...</div>`
    • Shows carbon footprint to user
```

---

## Technology Stack Layers

```
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE LAYER                    │
├─────────────────────────────────────────────────────────────┤
│  • HTML5 (structure)                                       │
│  • CSS3 (styling)                                          │
│  • JavaScript ES6 (logic)                                   │
│  • Fetch API (HTTP requests)                                │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/JSON
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                     APPLICATION LAYER                       │
├─────────────────────────────────────────────────────────────┤
│  • Flask 3.0 (web framework)                               │
│  • Flask-CORS (cross-origin)                               │
│  • Werkzeug (WSGI utilities)                               │
│  • Python 3.x (language)                                    │
└────────────────────────┬────────────────────────────────────┘
                         │ Function calls
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                     BUSINESS LOGIC LAYER                    │
├─────────────────────────────────────────────────────────────┤
│  • Carbon prediction logic                                  │
│  • Schedule optimization                                    │
│  • Location recommendations                                 │
│  • Feature engineering                                      │
└────────────────────────┬────────────────────────────────────┘
                         │ Model inference
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                     MACHINE LEARNING LAYER                  │
├─────────────────────────────────────────────────────────────┤
│  • Scikit-learn 1.3.2 (ML framework)                       │
│  • Random Forest Regressor (algorithm)                      │
│  • Pandas 2.1.4 (data structures)                          │
│  • NumPy 1.26.2 (numerical computing)                      │
│  • Joblib 1.3.2 (serialization)                            │
└────────────────────────┬────────────────────────────────────┘
                         │ File I/O
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                       DATA LAYER                            │
├─────────────────────────────────────────────────────────────┤
│  • noida_carbon_workload_model.pkl (trained model)         │
│  • noida_carbon_workload_dataset.csv (training data)       │
│  • File system (storage)                                    │
└─────────────────────────────────────────────────────────────┘
```

---

## Deployment Architecture (Future Production)

```
┌─────────────────────────────────────────────────────────────────┐
│                        USERS (Browsers)                         │
└────────────────────┬────────────────────────────────────────────┘
                     │ HTTPS
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                    CDN / Static Hosting                         │
│                  (Netlify / Vercel / Azure)                     │
├─────────────────────────────────────────────────────────────────┤
│  • index.html, App.js, api.js                                  │
│  • Cached globally                                              │
│  • Auto SSL                                                     │
└────────────────────┬────────────────────────────────────────────┘
                     │ API calls
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                     Load Balancer                               │
│                  (Azure / AWS / Heroku)                         │
└────────────┬───────────────────────┬────────────────────────────┘
             │                       │
             ▼                       ▼
┌────────────────────┐    ┌────────────────────┐
│  Flask Instance 1  │    │  Flask Instance 2  │
│  (Gunicorn)        │    │  (Gunicorn)        │
├────────────────────┤    ├────────────────────┤
│  • app/            │    │  • app/            │
│  • model/          │    │  • model/          │
└────────┬───────────┘    └────────┬───────────┘
         │                         │
         └─────────┬───────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────────────┐
│                  Shared Model Storage                           │
│                  (Azure Blob / S3)                              │
├─────────────────────────────────────────────────────────────────┤
│  • noida_carbon_workload_model.pkl                             │
│  • Versioned                                                    │
│  • Fast access                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Development vs Production

```
┌──────────────────────────────────────────────────────────────┐
│                      DEVELOPMENT                             │
├──────────────────────────────────────────────────────────────┤
│  Frontend:  http://localhost:3000                           │
│             live-server / open index.html                    │
│                                                              │
│  Backend:   http://localhost:5000                           │
│             python run.py                                    │
│             Debug mode ON                                    │
│                                                              │
│  Model:     Local file (model/)                             │
│             Direct disk access                               │
│                                                              │
│  Logs:      Console output                                   │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                      PRODUCTION                              │
├──────────────────────────────────────────────────────────────┤
│  Frontend:  https://noida-carbon.netlify.app                │
│             Served from CDN                                  │
│             Minified, bundled                                │
│                                                              │
│  Backend:   https://api.noida-carbon.com                    │
│             gunicorn -w 4 app:create_app()                  │
│             Debug mode OFF                                   │
│                                                              │
│  Model:     Cloud storage                                    │
│             Cached in memory                                 │
│                                                              │
│  Logs:      Cloud logging service                           │
│             Application Insights / CloudWatch                │
└──────────────────────────────────────────────────────────────┘
```

---

These diagrams should help you visualize how all the components work together! 🎨
