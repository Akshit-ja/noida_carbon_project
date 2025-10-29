# 📁 Project Reorganization Plan

## Current Issues:
- ❌ Too many README/guide files in root (20+ markdown files)
- ❌ Duplicate files (model/ vs data/)
- ❌ Multiple HTML test files in frontend
- ❌ Batch files scattered in root
- ❌ Unclear project structure

## New Structure:

```
noida_carbon_project/
│
├── 📂 app/                          # Backend application
│   ├── __init__.py
│   ├── run.py                       # Main entry point
│   ├── extensions.py                # Flask extensions
│   ├── config.py                    # Configuration
│   │
│   ├── 📂 models/                   # Business logic & ML
│   │   ├── carbon_model.py          # Carbon prediction
│   │   ├── ml_model_optimizer.py    # Model optimization
│   │   └── user_model.py            # User management
│   │
│   ├── 📂 routes/                   # API endpoints
│   │   ├── main.py                  # Main routes
│   │   ├── auth_routes.py           # Authentication
│   │   └── optimizer_routes.py      # Optimizer endpoints
│   │
│   ├── 📂 services/                 # Helper services
│   │   └── auth_service.py          # Auth utilities
│   │
│   └── 📂 ml_training/              # Model training scripts
│       ├── train_model.py           # Full training
│       └── train_model_fast.py      # Quick training
│
├── 📂 data/                         # Data & trained models
│   ├── carbon_model.pkl             # Trained ML model
│   ├── users.json                   # User database
│   └── noida_carbon_workload_dataset.csv
│
├── 📂 frontend/                     # Frontend application
│   └── 📂 public/
│       ├── index.html               # Main entry (production)
│       ├── auth.js
│       ├── dashboard.js
│       ├── motivation.js
│       ├── styles.css
│       └── 📂 archive/              # Old test files
│
├── 📂 docs/                         # Documentation
│   ├── 📂 guides/                   # How-to guides
│   │   ├── QUICK_START.md
│   │   ├── COMPLETE_GUIDE.md
│   │   └── DEBUGGING_GUIDE.md
│   │
│   ├── 📂 architecture/             # Technical docs
│   │   ├── ARCHITECTURE_DIAGRAMS.md
│   │   ├── DATA_FLOW_DIAGRAM.md
│   │   └── INTEGRATION_GUIDE.md
│   │
│   └── 📂 reports/                  # Bug fixes & progress
│       ├── BUG_FIX_REPORT.md
│       ├── SUCCESS_STORY.md
│       └── PROJECT_SUMMARY.md
│
├── 📂 scripts/                      # Utility scripts
│   ├── 📂 windows/                  # Windows batch files
│   │   ├── LAUNCH.bat
│   │   ├── START_WITH_VENV.bat
│   │   └── TEST_ALL.bat
│   │
│   └── 📂 powershell/              # PowerShell scripts
│       ├── LAUNCH.ps1
│       └── START_WITH_VENV.ps1
│
├── 📂 tests/                        # Test files
│   └── (test files)
│
├── 📂 venv/                         # Virtual environment
│
├── .gitignore
├── requirements.txt
├── README.md                        # Main project README
└── config.py                        # Root configuration
```

## Changes to Make:

### 1. Create New Directories
- ✅ `docs/` - All documentation
- ✅ `docs/guides/` - User guides
- ✅ `docs/architecture/` - Technical docs
- ✅ `docs/reports/` - Progress reports
- ✅ `scripts/` - All executable scripts
- ✅ `scripts/windows/` - Batch files
- ✅ `scripts/powershell/` - PS1 files
- ✅ `app/ml_training/` - Training scripts
- ✅ `frontend/public/archive/` - Old test files

### 2. Move Documentation Files
- Move 20+ MD files from root → `docs/` subfolders
- Keep only `README.md` in root

### 3. Move Scripts
- Move all `.bat` files → `scripts/windows/`
- Move all `.ps1` files → `scripts/powershell/`

### 4. Clean Up Frontend
- Move test HTML files → `frontend/public/archive/`
- Rename `index-new.html` → `index.html` (production)

### 5. Consolidate ML Code
- Move training scripts → `app/ml_training/`

### 6. Remove Duplicates
- Delete empty `model/` folder
- Keep only `data/` for models

## Benefits:
✅ Clear separation of concerns
✅ Easy to find files
✅ Professional structure
✅ Scalable for future growth
✅ Better for Git/version control
✅ Easier onboarding for new developers
