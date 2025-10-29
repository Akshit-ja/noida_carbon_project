# 📍 Quick Reference - File Locations

## 🚀 Common Tasks

### Start the Application
```bash
# Easy way
.\scripts\windows\START_WITH_VENV.bat

# Manual way
.\venv\Scripts\activate
python app\run.py
start frontend\public\index.html
```

### Train ML Model
```bash
python app\ml_training\train_model_fast.py
```

### Run Tests
```bash
.\scripts\windows\TEST_ALL.bat
```

---

## 📁 Where to Find Things

### **Code**
| What | Where |
|------|-------|
| Backend entry point | `app/run.py` |
| ML models | `app/models/` |
| API routes | `app/routes/` |
| Frontend | `frontend/public/index.html` |
| JavaScript | `frontend/public/*.js` |
| Styles | `frontend/public/styles.css` |

### **Data**
| What | Where |
|------|-------|
| Trained model | `data/carbon_model.pkl` |
| User database | `data/users.json` |
| Training dataset | `data/noida_carbon_workload_dataset.csv` |

### **Documentation**
| What | Where |
|------|-------|
| Getting started | `docs/guides/QUICK_START.md` |
| Full guide | `docs/guides/COMPLETE_GUIDE.md` |
| Troubleshooting | `docs/guides/DEBUGGING_GUIDE.md` |
| Architecture | `docs/architecture/` |
| Bug fixes | `docs/reports/` |

### **Scripts**
| What | Where |
|------|-------|
| Windows batch files | `scripts/windows/` |
| PowerShell scripts | `scripts/powershell/` |
| ML training | `app/ml_training/` |

### **Tests & Archives**
| What | Where |
|------|-------|
| Test files | `tests/` |
| Old frontend files | `frontend/public/archive/` |

---

## 🔗 Important URLs

- Backend: http://localhost:5000
- Frontend: `frontend/public/index.html`
- Demo Login: demo@greencompute.com / demo123

---

## 📝 Notes

- Main README: `README.md` (root)
- Reorganization details: `REORGANIZATION_COMPLETE.md`
- Always use `Ctrl+Shift+R` after updates
