# 🐍 Virtual Environment Setup Guide

## Issue: Python 3.13 Compatibility

Python 3.13 has some breaking changes with pip in virtual environments due to ctypes changes.

---

## ✅ **Solution 1: Install Python 3.11 or 3.12** (Recommended)

### **Step 1: Download Python 3.11 or 3.12**
- Visit: https://www.python.org/downloads/
- Download: **Python 3.11.x** or **Python 3.12.x** (stable versions)
- Install to: `C:\Python311` or `C:\Python312`
- ⚠️ **Check "Add to PATH"** during installation

### **Step 2: Create Virtual Environment**
```powershell
# Navigate to project
cd "d:\github projects\noida_carbon_project"

# Create venv with Python 3.11/3.12 (replace py with your Python command)
py -3.11 -m venv venv
# OR
py -3.12 -m venv venv
# OR if you installed to specific location
C:\Python311\python.exe -m venv venv
```

### **Step 3: Activate Virtual Environment**
```powershell
.\venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

### **Step 4: Upgrade pip**
```powershell
python -m pip install --upgrade pip
```

### **Step 5: Install Dependencies**
```powershell
pip install Flask==3.0.0 Flask-CORS==4.0.0 pandas==2.1.4 scikit-learn==1.3.2 joblib==1.3.2 numpy==1.26.2
```

### **Step 6: Run Backend**
```powershell
cd app
python run.py
```

### **Step 7: Open Frontend**
Open `frontend\public\index-new.html` in your browser.

---

## ✅ **Solution 2: Use Conda** (Alternative)

If you have Anaconda/Miniconda installed:

```powershell
# Create conda environment
conda create -n greencompute python=3.11 -y

# Activate
conda activate greencompute

# Install dependencies
pip install Flask==3.0.0 Flask-CORS==4.0.0 pandas==2.1.4 scikit-learn==1.3.2 joblib==1.3.2 numpy==1.26.2

# Run
cd app
python run.py
```

---

## ✅ **Solution 3: Use System Python (Temporary Workaround)**

If you must use Python 3.13 for now:

```powershell
# Install globally (not in venv)
pip install Flask Flask-CORS pandas scikit-learn joblib numpy

# Run directly
cd app
python run.py
```

⚠️ **Note:** This installs packages globally, not isolated in a virtual environment.

---

## 🚀 **Quick Start After Setup**

Once you have a working virtual environment:

### **Every Time You Work on the Project:**

```powershell
# 1. Activate virtual environment
cd "d:\github projects\noida_carbon_project"
.\venv\Scripts\activate

# 2. Start backend
cd app
python run.py

# 3. Open frontend (in another terminal or browser)
# Just open: frontend\public\index-new.html
```

---

## 📋 **Verify Your Setup**

```powershell
# Check Python version (should be 3.11 or 3.12)
python --version

# Check if Flask is installed
python -c "import flask; print(flask.__version__)"

# List installed packages
pip list
```

Expected packages:
- Flask (3.0.0)
- Flask-CORS (4.0.0)
- pandas (2.1.4)
- scikit-learn (1.3.2)
- joblib (1.3.2)
- numpy (1.26.2)

---

## 🎯 **Why Python 3.11/3.12?**

- ✅ Fully compatible with all our dependencies
- ✅ Stable and tested
- ✅ Works perfectly with Flask 3.0.0
- ✅ No ctypes issues in virtual environments
- ✅ Better scikit-learn performance

---

## 🔧 **Troubleshooting**

### **"python not found" after installing**
- Restart your terminal
- Or use full path: `C:\Python311\python.exe`

### **"No module named 'flask'"**
- Make sure venv is activated (you see `(venv)` in prompt)
- Run: `pip install Flask Flask-CORS`

### **Still getting errors?**
- Delete venv folder: `Remove-Item -Recurse -Force venv`
- Start fresh with Python 3.11/3.12

---

## 📌 **Recommended: Python 3.11.9**

This is the most stable version for our project:
- Download: https://www.python.org/downloads/release/python-3119/
- File: **Windows installer (64-bit)**
- Install location: `C:\Python311`
- ✅ Add to PATH

---

## 🎉 **Once Set Up**

Create a launch script for easy startup:

**`start_project.bat`:**
```batch
@echo off
call venv\Scripts\activate.bat
cd app
python run.py
```

Then just double-click to start!

---

**Need help? Check:** `START_HERE.md` or `COMPLETE_GUIDE.md`
