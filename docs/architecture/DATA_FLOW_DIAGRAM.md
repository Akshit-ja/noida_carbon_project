# 🔄 Data Flow Diagram - Carbon Reduction Platform

## 📊 How Stats Persistence Works

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER STATS PERSISTENCE                        │
└─────────────────────────────────────────────────────────────────┘

1. LOGIN
   Browser                 Backend                   File System
   ┌──────┐               ┌──────┐                  ┌──────────┐
   │      │──POST login──→│      │──load_users()──→│users.json│
   │      │               │ Auth │←────read────────│          │
   │      │←──token+──────│      │                  │{         │
   │      │   stats       │      │                  │ "demo@": │
   │      │               └──────┘                  │   {      │
   │      │                                          │   carbon:│
   │      │                                          │    342.7 │
   └──────┘                                          │   }      │
                                                     │}         │
                                                     └──────────┘

2. USE FEATURE (e.g., Schedule Task)
   Browser                 Backend                   File System
   ┌──────┐               ┌────────┐                ┌──────────┐
   │      │─POST schedule→│        │                │          │
   │      │  +auth token  │ Routes │                │          │
   │      │               │        │                │          │
   │      │               ├────────┤                │          │
   │      │               │ Carbon │─predict()      │          │
   │      │               │ Model  │  savings=8.5kg │          │
   │      │               ├────────┤                │          │
   │      │               │        │─update_carbon_ │          │
   │      │               │  Auth  │ savings()      │          │
   │      │               │        │─load_users()─→│users.json│
   │      │               │        │←─read──────────│          │
   │      │               │        │                │  342.7   │
   │      │               │        │─ +8.5 = 351.2  │          │
   │      │               │        │─save_users()─→│          │
   │      │               │        │──write───────→│  351.2✅ │
   │      │←─results──────│        │                │          │
   │      │  savings:8.5  └────────┘                └──────────┘
   │      │                                          PERSISTED!
   └──────┘

3. LOGOUT
   Browser                 Backend                   File System
   ┌──────┐               ┌──────┐                  ┌──────────┐
   │      │─POST logout──→│      │                  │users.json│
   │      │               │ Auth │                  │          │
   │      │               │      │─delete session   │  351.2   │
   │      │←─success──────│      │  (in-memory)     │  ^^^^^^  │
   │      │               └──────┘                  │  STAYS!  │
   └──────┘                                          └──────────┘

4. CLOSE BROWSER
   ┌──────┐                                          ┌──────────┐
   │      │  All in-memory data cleared              │users.json│
   │  ❌  │  Browser cache cleared (if hard refresh) │          │
   │      │                                           │  351.2   │
   └──────┘                                           │  ^^^^^^  │
                                                      │  STAYS!  │
                                                      └──────────┘

5. LOGIN AGAIN (Same User)
   Browser                 Backend                   File System
   ┌──────┐               ┌──────┐                  ┌──────────┐
   │      │──POST login──→│      │──load_users()──→│users.json│
   │      │               │ Auth │←────read────────│          │
   │      │←──token+──────│      │                  │  351.2   │
   │      │   stats       │      │                  │  ^^^^^^  │
   │      │  carbon:351.2 │      │                  │ LOADED!  │
   │      │  ✅ RESTORED! └──────┘                  └──────────┘
   └──────┘

RESULT: Stats are PERMANENT unless you delete users.json! ✅
```

---

## 🤖 How ML Model Optimizer Works

```
┌─────────────────────────────────────────────────────────────────┐
│              ML MODEL OPTIMIZER DATA FLOW                        │
└─────────────────────────────────────────────────────────────────┘

Browser                        Backend
┌──────────────┐              ┌────────────────────────┐
│              │              │                        │
│ 1. User fills│              │                        │
│    form:     │              │                        │
│    - Size:5.2│              │                        │
│    - Type:img│              │                        │
│    - Use:prod│              │                        │
│    - Acc:90% │              │                        │
│              │              │                        │
│ 2. Click btn │              │                        │
│              │              │                        │
│   ↓          │              │                        │
│              │              │                        │
│ handleOptimizer()           │                        │
│   ↓          │              │                        │
│ Convert      │              │                        │
│ 90% → 0.90   │              │                        │
│   ↓          │              │                        │
│ POST request─┼─────────────→│ /optimizer/recommend   │
│              │  {           │                        │
│              │   dataset:5.2│   ↓                    │
│              │   type:"img" │                        │
│              │   use:"prod" │ verify_session(token)  │
│              │   acc:0.90   │   ↓                    │
│              │  }           │ recommend_ml_model()   │
│              │              │   ↓                    │
│              │              │ Loop through models:   │
│              │              │  - quantized (1.0x)    │
│              │              │  - efficient (1.5x)    │
│              │              │  - standard  (2.0x)    │
│              │              │   ↓                    │
│              │              │ Check accuracy_tradeoff│
│              │              │ quantized: 0.95 ✅     │
│              │              │ (0.95 >= 0.90)         │
│              │              │   ↓                    │
│              │              │ Calculate emissions:   │
│              │              │ energy = 5.2*3.0*1.0   │
│              │              │ carbon = energy*487.5  │
│              │              │   ↓                    │
│              │              │ Sort by efficiency     │
│              │              │ BEST = quantized ✅    │
│              │              │   ↓                    │
│              │←─────────────┤ Response:              │
│              │  {           │  {                     │
│              │   status:"ok"│   recommendation: {    │
│              │   recommend: │     best_model: {      │
│              │     best:{   │       model_type:      │
│              │       type:  │         "quantized"    │
│              │      "quant" │       energy:15.6      │
│              │       energy │       accuracy:0.95    │
│              │       savings│       carbon_savings   │
│              │     }        │         _vs_std:50%    │
│              │   impact:{   │     }                  │
│              │     annual   │   }                    │
│              │     trees    │   impact: {            │
│              │   }          │     annual:5694kg      │
│              │  }           │     trees:271          │
│   ↓          │              │   }                    │
│              │              │  }                     │
│ displayOptimizerResults()   │                        │
│   ↓          │              └────────────────────────┘
│ Extract data:│
│ const rec =  │
│   data.recommendation
│ const best = │
│   rec.best_model
│   ↓          │
│ Build HTML:  │
│ - Model:     │
│   best.model_type
│ - Energy:    │
│   best.energy_consumption
│ - Accuracy:  │
│   best.accuracy*100
│ - Savings:   │
│   impact.annual_carbon_saved
│   ↓          │
│ resultsDiv.  │
│ innerHTML =  │
│   html       │
│   ↓          │
│ ┌──────────┐ │
│ │ QUANTIZED│ │
│ │ Energy:  │ │
│ │ 15.6 kWh │ │
│ │ Acc: 95% │ │
│ │ Trees:271│ │
│ │ Best for:│ │
│ │ • large  │ │
│ │ • prod   │ │
│ └──────────┘ │
│              │
│ Show popup   │
│ "🌱 You're   │
│  on the      │
│  journey!"   │
└──────────────┘
```

---

## 📊 How Compare Models Works

```
┌─────────────────────────────────────────────────────────────────┐
│                COMPARE MODELS DATA FLOW                          │
└─────────────────────────────────────────────────────────────────┘

Browser                        Backend
┌──────────────┐              ┌────────────────────────┐
│              │              │                        │
│ 1. User fills│              │                        │
│    form:     │              │                        │
│    - Job:50  │              │                        │
│    - Loc:ND  │              │                        │
│    - Tasks:3 │              │                        │
│              │              │                        │
│ 2. Click btn │              │                        │
│   ↓          │              │                        │
│ handleCompare()             │                        │
│   ↓          │              │                        │
│ Convert      │              │                        │
│ "Noida/Delhi"│              │                        │
│    ↓         │              │                        │
│ "noida-delhi"│              │                        │
│   ↓          │              │                        │
│ POST request─┼─────────────→│ /optimizer/compare     │
│              │  {           │                        │
│              │   job:50     │   ↓                    │
│              │   loc:"nd"   │                        │
│              │   tasks:3    │ verify_session()       │
│              │  }           │   ↓                    │
│              │              │ Load ML model          │
│              │              │   ↓                    │
│              │              │ Get hour & renewables  │
│              │              │ hour=14, renew=35%     │
│              │              │   ↓                    │
│              │              │ Loop 3 model types:    │
│              │              │                        │
│              │              │ ┌─ QUANTIZED ─────┐   │
│              │              │ │ Create DataFrame │   │
│              │              │ │ Predict carbon   │   │
│              │              │ │ Result: 24.5 kg  │   │
│              │              │ └──────────────────┘   │
│              │              │                        │
│              │              │ ┌─ EFFICIENT ─────┐   │
│              │              │ │ Create DataFrame │   │
│              │              │ │ Predict carbon   │   │
│              │              │ │ Result: 36.8 kg  │   │
│              │              │ └──────────────────┘   │
│              │              │                        │
│              │              │ ┌─ STANDARD ──────┐   │
│              │              │ │ Create DataFrame │   │
│              │              │ │ Predict carbon   │   │
│              │              │ │ Result: 49.0 kg  │   │
│              │              │ └──────────────────┘   │
│              │              │   ↓                    │
│              │              │ Sort by emissions:     │
│              │              │ [quantized, efficient, │
│              │              │  standard]             │
│              │              │   ↓                    │
│              │              │ Calculate savings:     │
│              │              │ 49.0-24.5 = 24.5 kg    │
│              │              │ 24.5/49.0 = 50%        │
│              │              │   ↓                    │
│              │              │ Update user stats:     │
│              │              │ update_carbon_savings( │
│              │              │   email, 24.5 kg)      │
│              │              │   ↓                    │
│              │←─────────────┤ Response:              │
│              │  {           │  {                     │
│              │   status:"ok"│   comparison: {        │
│              │   comparison │     comparisons: [     │
│              │     comps:[  │       {type:"quant",   │
│              │       {quant │        carbon:24.5},   │
│              │        24.5} │       {type:"eff",     │
│              │       {eff   │        carbon:36.8},   │
│              │        36.8} │       {type:"std",     │
│              │       {std   │        carbon:49.0}    │
│              │        49.0} │     ],                 │
│              │     ]        │     savings: {         │
│              │     savings: │       kg_co2e:24.5,    │
│              │      {kg:24.5│       percentage:50    │
│              │       pct:50}│     }                  │
│              │   }          │   }                    │
│              │  }           │  }                     │
│   ↓          │              └────────────────────────┘
│              │
│ displayComparisonResults()
│   ↓          │
│ Extract:     │
│ const comp = │
│  data.comparison
│ const comps =│
│  comp.comparisons
│   ↓          │
│ Loop & build │
│ model cards: │
│   ↓          │
│ ┌──────────┬┬──────────┬┬──────────┐
│ │QUANTIZED ││EFFICIENT ││STANDARD  │
│ │⭐ BEST   ││          ││          │
│ │24.5 kg   ││36.8 kg   ││49.0 kg   │
│ │-50% ✅   ││-25% 🟢   ││baseline  │
│ │Acc: 95%  ││Acc: 98%  ││Acc: 100% │
│ └──────────┴┴──────────┴┴──────────┘
│              │
│ Impact stats:│
│ ┌──────────────────────────────────┐
│ │ By choosing QUANTIZED:           │
│ │ • Carbon Saved: 24.5 kg ✅       │
│ │ • Savings: 50%                   │
│ │ • Trees: 1 🌳 (24.5/21)          │
│ │ • Car Days: 2 🚗 (24.5/12)       │
│ └──────────────────────────────────┘
│              │
│ Update stats:│
│ loadUserProfile()
│   ↓          │
│ Top banner:  │
│ 342.7 → 367.2│ (+24.5)
│ Trees: 16→17 │
│              │
│ Show popup   │
│ "🎯 Almost   │
│  there!"     │
└──────────────┘
```

---

## 🔑 Key Points

### Data Persistence ✅
```
LOGIN → users.json read → stats displayed
USE FEATURE → calculate savings → users.json write → stats updated
LOGOUT → session deleted (memory) → users.json UNCHANGED
RE-LOGIN → users.json read → stats RESTORED ✅
```

### Why Stats Persist:
1. `users.json` is a **FILE** on disk, not in memory
2. File survives:
   - ✅ Browser close
   - ✅ Logout
   - ✅ Backend restart
   - ✅ Computer reboot
3. Only way to reset:
   - ❌ Delete `data/users.json` file
   - ❌ Or create new user account

### Backend Response Structure:
```javascript
// Optimizer Response
{
  status: "success",
  recommendation: {            ← Nested here!
    best_model: {
      model_type: "quantized",
      energy_consumption: 15.6,
      accuracy_tradeoff: 0.95
    }
  },
  impact: {                    ← Separate object
    annual_carbon_saved_kg: 5694,
    trees_equivalent: 271
  }
}

// Compare Response
{
  status: "success",
  comparison: {                ← Nested here!
    comparisons: [             ← Array, not object!
      { model_type: "quantized", carbon_emissions: 24.5 },
      { model_type: "efficient", carbon_emissions: 36.8 },
      { model_type: "standard", carbon_emissions: 49.0 }
    ],
    savings: {
      kg_co2e: 24.5,
      percentage: 50
    }
  }
}
```

### Frontend Extraction:
```javascript
// OLD (BROKEN) ❌
const model = data.recommended_model;  // undefined!

// NEW (FIXED) ✅
const rec = data.recommendation || {};
const best = rec.best_model || {};
const model = best.model_type;  // "quantized" ✅
```

---

This visualization should help you understand exactly how data flows through the system and why your stats persist! 🎯
