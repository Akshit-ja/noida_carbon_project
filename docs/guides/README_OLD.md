# Noida Carbon Workload Project

A machine learning-based application for predicting carbon footprint and optimizing workload scheduling to reduce carbon emissions in Indian data centers.

## 🌟 What This Project Does

This system helps IT companies in India **reduce their carbon footprint** by:

1. **Predicting** carbon emissions for computing workloads based on location, time, and model type
2. **Optimizing** when to run tasks (scheduling during solar peak hours: 10-16)
3. **Recommending** the best location (Noida/Mumbai/Bengaluru) and model type to minimize CO2

### Key Features

- 🎯 **ML-powered predictions** using Random Forest trained on Noida/India grid data
- ⏰ **Smart scheduling** to leverage renewable energy peaks
- 🗺️ **Multi-location optimization** comparing Noida (750 gCO2/kWh), Mumbai (700), Bengaluru (650)
- 🚀 **Real-time API** with Flask backend
- 🎨 **Beautiful web interface** with gradient UI

## 📚 Documentation

| Document | Description | For Who |
|----------|-------------|---------|
| **[QUICK_START.md](QUICK_START.md)** | 🚀 Simple step-by-step tutorial | **START HERE!** Beginners |
| **[INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)** | 🔧 Detailed technical integration | Developers |
| **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** | 📊 Complete project reference | All users |
| **[ARCHITECTURE_DIAGRAMS.md](ARCHITECTURE_DIAGRAMS.md)** | 🎨 Visual architecture diagrams | Visual learners |
| **README.md** | 📖 This file - Overview | Everyone |

## 🚀 Quick Start (TL;DR)

```powershell
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download model from Google Colab and place in model/ folder
#    - noida_carbon_workload_model.pkl
#    - noida_carbon_workload_dataset.csv

# 3. Start backend
python run.py

# 4. Open frontend
cd frontend\public
start index.html

# Access at:
# - Backend: http://localhost:5000
# - Frontend: http://localhost:3000 (if using live-server)
```

**📘 For detailed setup instructions, see [QUICK_START.md](QUICK_START.md)**

## Project Structure

```
noida_carbon_project/
│
├── app/                        # Main backend application package
│   ├── __init__.py             # Application factory
│   ├── routes/                 # API endpoints
│   │   └── main.py
│   ├── models/                 # ML model logic
│   │   └── carbon_model.py
│   ├── services/               # Business logic
│   │   └── scheduler.py
│   ├── static/                 # Static files
│   ├── templates/              # HTML templates
│   └── extensions.py           # Flask extensions
│
├── config.py                   # Configuration settings
├── run.py                      # Entry point
├── requirements.txt            # Python dependencies
├── tests/                      # Tests
│   └── test_api.py
│
├── model/                      # ML model files
│   ├── noida_carbon_workload_model.pkl
│   └── noida_carbon_workload_dataset.csv
│
└── frontend/                   # Frontend code
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── App.js
    │   ├── api.js
    │   └── components/
    └── package.json
```

## Features

- **Carbon Footprint Prediction**: ML-based prediction of workload carbon emissions using Random Forest
- **Workload Scheduling**: Optimize scheduling to reduce carbon footprint (15-20% reduction)
- **Multi-Location Optimization**: Compare and recommend best Indian data center location
- **REST API**: Flask-based API for predictions and scheduling
- **Web Interface**: Beautiful gradient UI with three main features:
  - Carbon Prediction
  - Schedule Optimization  
  - Location/Model Recommendations

## 🔗 How It All Connects

### From Google Colab to Production

```
Google Colab (Train model)
    │
    ├─ Downloads: noida_carbon_workload_model.pkl
    └─ Downloads: noida_carbon_workload_dataset.csv
               │
               ▼
        model/ folder
               │
               ▼
    Flask Backend (Loads .pkl)
               │
               ▼ HTTP/JSON
        Web Frontend
```

**See [ARCHITECTURE_DIAGRAMS.md](ARCHITECTURE_DIAGRAMS.md) for detailed visual diagrams.**

## 🧠 ML Model Details

**Trained in Google Colab with:**
- **Algorithm**: Random Forest Regressor (350 trees)
- **Dataset**: 10,000 Noida-specific workload samples
- **Features** (8): job_size, schedule_hour, location, model_type, renewable_fraction, carbon_intensity, num_tasks, org_id
- **Output**: carbon_emissions (kg CO2e)
- **Performance**: R² ~0.95-0.98, MAE ~15-25 kg CO2e

**Indian Grid Parameters:**
- Noida/Delhi: 750 gCO2/kWh (coal-heavy)
- Mumbai: 700 gCO2/kWh
- Bengaluru: 650 gCO2/kWh (cleaner)
- Renewable peak: 10-16 (solar hours, ~40-50% renewable)

## Features

- **Carbon Footprint Prediction**: ML-based prediction of workload carbon emissions
- **Workload Scheduling**: Optimize scheduling to reduce carbon footprint
- **REST API**: Flask-based API for predictions and scheduling
- **Web Interface**: Simple frontend for interaction

## Installation

### Backend Setup

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Place your model files in the `model/` directory:
   - `noida_carbon_workload_model.pkl`
   - `noida_carbon_workload_dataset.csv`

3. Run the Flask application:
```bash
python run.py
```

The API will be available at `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the frontend (or open `public/index.html` directly):
```bash
npm start
```

## API Endpoints

### Health Check
```http
GET /
```
Returns API status and available endpoints.

### Predict Carbon Footprint
```http
POST /predict
Content-Type: application/json

{
  "job_size": 50,              // GPU hours or workload units
  "location": "noida-delhi",   // noida-delhi | mumbai | bengaluru
  "model_type": "standard",    // standard | efficient | quantized
  "num_tasks": 3,              // Number of parallel tasks
  "schedule_hour": 14          // Optional: hour 0-23 (defaults to now)
}
```

**Response:**
```json
{
  "status": "success",
  "prediction": {
    "carbon_footprint": 234.56,
    "unit": "kg CO2e",
    "location": "noida-delhi",
    "renewable_fraction": 35.2,
    "carbon_intensity": 486
  }
}
```

### Find Optimal Schedule
```http
POST /schedule
Content-Type: application/json

{
  "job_size": 50,
  "location": "noida-delhi",
  "model_type": "standard",
  "flexibility_hours": 24      // How many hours ahead to search
}
```

**Response:**
```json
{
  "status": "success",
  "schedule": {
    "current_emission": 250.0,
    "optimal_emission": 200.5,
    "savings": 49.5,
    "savings_percentage": 19.8,
    "optimal_hour": 12
  }
}
```

### Get Location/Model Recommendations
```http
POST /optimize
Content-Type: application/json

{
  "job_size": 50,
  "num_tasks": 3
}
```

**Response:**
```json
{
  "status": "success",
  "best_recommendation": {
    "location": "bengaluru",
    "model_type": "quantized",
    "emission": 150.2
  },
  "all_options": [
    {"location": "bengaluru", "model_type": "quantized", "emission": 150.2},
    {"location": "mumbai", "model_type": "efficient", "emission": 175.8},
    ...
  ]
}
```

## Testing

Run tests with pytest:
```bash
pytest tests/
```

**Test endpoints with PowerShell:**
```powershell
# Test prediction
$body = @{
    job_size = 50
    location = "noida-delhi"
    model_type = "standard"
    num_tasks = 3
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/predict" -Method Post -Body $body -ContentType "application/json"
```

## Configuration

Edit `config.py` to modify:
- API settings
- Model paths
- CORS settings
- Scheduling parameters

## Development

- Backend: Flask + Python
- Frontend: Vanilla JS (can be upgraded to React)
- ML: scikit-learn, pandas, numpy

## Next Steps

1. ✅ Add your trained ML model to the `model/` directory
2. 📊 Customize the frontend UI as needed
3. 🔐 Add authentication if required for production
4. 🌐 Integrate real-time carbon intensity API (Electricity Maps)
5. 📈 Add visualization charts for hourly carbon trends
6. 💾 Add database for prediction history
7. 🚀 Deploy to production (Azure, AWS, Heroku)

## 🎓 Learning Resources

- **Your ML Code**: See Google Colab notebook
- **Flask Tutorial**: https://flask.palletsprojects.com/
- **Scikit-learn Docs**: https://scikit-learn.org/
- **Electricity Maps API**: https://api.electricitymaps.com/
- **Carbon Aware Computing**: https://principles.green/

## 📊 Expected Results

From your Colab training:
- **Model Accuracy**: R² ~0.95-0.98
- **Prediction Error**: MAE ~15-25 kg CO2e
- **Scheduling Savings**: 15-20% carbon reduction
- **Top Feature**: carbon_intensity (~40% importance)

## 🤝 Contributing

This is a learning project. Feel free to:
- Add new features (real-time data, charts, etc.)
- Improve ML model (add more locations, update grid data)
- Enhance UI/UX
- Add comprehensive tests

## 📝 Troubleshooting

**Model file not found?**
- Make sure `noida_carbon_workload_model.pkl` is in the `model/` folder
- Download from Colab: `files.download(str(MODEL_PATH))`

**Import errors?**
- Run: `pip install -r requirements.txt`
- Check Python version: 3.8+ recommended

**CORS errors?**
- Already handled with flask-cors
- Make sure Flask is running

**Frontend can't connect?**
- Check backend is running: http://localhost:5000/
- Check API_BASE_URL in `frontend/src/api.js`

**Need more help?** See [QUICK_START.md](QUICK_START.md) or [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)

## 📧 Questions?

Check the documentation files:
1. **Quick Start**: [QUICK_START.md](QUICK_START.md) - For beginners
2. **Integration Guide**: [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md) - Technical details
3. **Project Summary**: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Complete reference
4. **Architecture Diagrams**: [ARCHITECTURE_DIAGRAMS.md](ARCHITECTURE_DIAGRAMS.md) - Visual guides

## License

MIT

---

**Built with ❤️ for sustainable computing in India** 🌱

*Reduce your carbon footprint, one workload at a time.*
