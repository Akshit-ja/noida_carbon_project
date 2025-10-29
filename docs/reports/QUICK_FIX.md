# 🎯 QUICK SOLUTION - Virtual Environment Setup

## ⚠️ Current Issue
**Python 3.13 has compatibility issues with pip in virtual environments.**

---

## ✅ **BEST SOLUTION** (5 minutes)

### **Step 1: Install Python 3.11**

1. Download: https://www.python.org/downloads/release/python-3119/
2. Click: **Windows installer (64-bit)**
3. During install: ✅ **CHECK "Add Python to PATH"**
4. Install location: `C:\Python311` (default is fine)

### **Step 2: Create Virtual Environment**

Open PowerShell in your project folder:
```powershell
cd "d:\github projects\noida_carbon_project"

# Use Python 3.11 to create venv
py -3.11 -m venv venv

# OR if py launcher doesn't work:
C:\Python311\python.exe -m venv venv
```

### **Step 3: Run Automated Setup**

Just double-click:
- **`START_WITH_VENV.bat`** (batch file)
- **OR** **`START_WITH_VENV.ps1`** (PowerShell)

This will:
- ✅ Activate virtual environment
- ✅ Install all dependencies
- ✅ Start the backend server

---

## 🚀 **MANUAL METHOD**

If you prefer manual control:

```powershell
# 1. Activate virtual environment
.\venv\Scripts\activate

# You should see (venv) in your prompt

# 2. Install dependencies
pip install Flask==3.0.0 Flask-CORS==4.0.0 pandas==2.1.4 scikit-learn==1.3.2 joblib==1.3.2 numpy==1.26.2

# 3. Start backend
cd app
python run.py

# 4. Open frontend (in browser)
# Navigate to: frontend\public\index-new.html
```

---

## 🔄 **TEMPORARY WORKAROUND** (If you can't install Python 3.11 right now)

Use system-wide installation (not recommended for production):

```powershell
# Install packages globally
pip install Flask Flask-CORS pandas scikit-learn joblib numpy

# Run without venv
cd app
python run.py
```

⚠️ **Note:** This installs packages globally, not in an isolated environment.

---

## 📋 **Verify Everything Works**

After setup, check:

```powershell
# Activate venv
.\venv\Scripts\activate

# Check Python version (should be 3.11)
python --version

# Check Flask is installed
python -c "import flask; print('✅ Flask:', flask.__version__)"

# Check all packages
pip list
```

You should see:
- Flask (3.0.0)
- Flask-CORS (4.0.0)
- pandas (2.1.4)
- scikit-learn (1.3.2)
- joblib (1.3.2)
- numpy (1.26.2)

---

## 🎉 **Once Working**

Every time you work on the project:

```powershell
# Activate venv
.\venv\Scripts\activate

# Start backend
cd app
python run.py

# Open frontend in browser
# Double-click: frontend\public\index-new.html
```

---

## 📚 **More Help**

- **Detailed guide:** `SETUP_VENV.md`
- **Quick start:** `START_HERE.md`
- **Full docs:** `COMPLETE_GUIDE.md`

---

## 💡 **Why Python 3.11?**

- ✅ Fully compatible with all dependencies
- ✅ No ctypes issues
- ✅ Stable and tested
- ✅ Works perfectly with Flask 3.0
- ✅ Recommended by scikit-learn

Python 3.13 is too new and has breaking changes.

---

## 🆘 **Still Having Issues?**

### **Problem: "python not found"**
**Solution:** 
- Restart your terminal/PowerShell
- Or use full path: `C:\Python311\python.exe`

### **Problem: "No module named flask"**
**Solution:**
- Make sure venv is activated (see `(venv)` in prompt)
- Run: `pip install Flask`

### **Problem: Virtual environment won't create**
**Solution:**
- Make sure you have Python 3.11 or 3.12
- Check: `python --version`
- Delete old venv: `Remove-Item -Recurse -Force venv`
- Try again: `python -m venv venv`

---

## ✨ **Success!**

When backend starts, you'll see:
```
============================================================
🌍 GreenCompute - Sustainable AI Platform
============================================================

🚀 Starting backend server...

✅ All routes registered successfully!

📡 Available Endpoints:
  - http://localhost:5000/              (Health check)
  - http://localhost:5000/auth/login    (Authentication)
  - http://localhost:5000/schedule      (Task scheduling)
  - http://localhost:5000/optimizer/    (ML optimization)

🧪 Demo Account:
  Email: demo@greencompute.com
  Password: demo123

============================================================
✨ Backend is ready! Open frontend to start saving CO₂!
============================================================

 * Running on http://127.0.0.1:5000
```

Then open `frontend\public\index-new.html` and login! 🌍💚
