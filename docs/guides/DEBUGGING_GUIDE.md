# 🐛 DEBUGGING SUMMARY - Session Issues

## Problem Identified
The page reloads when clicking buttons, and even when it doesn't reload, you get "Invalid session" (401 errors).

## Root Causes Found

### 1. **Form Submission Issue** ✅ FIXED
- **Problem**: Forms were submitting normally, causing page reload
- **Fix Applied**: Added `return false;` to all `onsubmit` handlers in HTML

### 2. **JavaScript Scope Issue** ✅ FIXED  
- **Problem**: Functions defined in separate JS files weren't accessible to inline HTML handlers
- **Fix Applied**: 
  - Made all handler functions globally accessible via `window` object
  - Added fallback token retrieval from localStorage

### 3. **Session Token Not Persisting** ⚠️ PARTIAL FIX
- **Problem**: Token saved during login but not being sent in subsequent requests
- **Evidence from logs**:
  ```
  127.0.0.1 - - [16/Oct/2025 02:52:54] "POST /auth/login HTTP/1.1" 200 -
  127.0.0.1 - - [16/Oct/2025 02:52:57] "GET /auth/profile HTTP/1.1" 401 -
  ```
  Login succeeds (200), but immediately after, profile request fails (401)

- **Possible Causes**:
  1. Token not being saved to `window.sessionToken` properly
  2. `loadUserProfile()` being called before token is fully saved
  3. Race condition between login and profile load

### 4. **Backend Session Storage** 🔍 NEEDS INVESTIGATION
- Sessions are stored in memory (`_sessions` dict in Python)
- Sessions expire after 24 hours
- **Potential issue**: Server restarts (auto-reload) clear all sessions!

## Backend Log Analysis

**Successful Flow** (one time it worked):
```
"POST /auth/login HTTP/1.1" 200     ← Login success
"POST /schedule HTTP/1.1" 200        ← Schedule worked!
```

**Failed Flows** (most attempts):
```
"POST /auth/login HTTP/1.1" 200      ← Login success  
"GET /auth/profile HTTP/1.1" 401     ← Profile fails immediately
"POST /schedule HTTP/1.1" 401        ← Schedule fails
```

## Next Steps to Fix

### Step 1: Check Browser Console
Open Developer Tools (F12) and look for:
- JavaScript errors
- Console.log messages we added
- Network tab showing Authorization headers

### Step 2: Test Sequence
1. Open `test-forms.html` - verify forms don't reload
2. Open `index-new.html` with F12 console open
3. Login and watch console for our debug messages:
   - `[Auth] Auth.js loaded and functions registered`
   - `[Dashboard] Dashboard.js loaded successfully`
   - `[Schedule] Function called, event:...`
4. Check if token appears in console logs

### Step 3: Potential Fix - Add Delay
The `loadUserProfile()` might be racing with token save. Try adding delay:
```javascript
// In handleLogin after saving token
setTimeout(() => loadUserProfile(), 100);
```

### Step 4: Backend Session Persistence
The in-memory sessions are lost on server restart. Consider:
- Save sessions to `data/sessions.json`
- Or use longer-lived file-based sessions

## Files Modified

✅ `/frontend/public/index-new.html` - Added `return false;` to all forms
✅ `/frontend/public/auth.js` - Made functions global, added window.sessionToken
✅ `/frontend/public/dashboard.js` - Made functions global, added console.log debugging
✅ `/frontend/public/motivation.js` - Made functions global
✅ `/app/models/carbon_model.py` - Fixed model path and encoding

## Current Status

**What Works:**
- ✅ Backend server running
- ✅ Model file created (`carbon_model.pkl`)
- ✅ Login endpoint (POST /auth/login returns 200)
- ✅ CORS configured properly
- ✅ Forms have prevent default

**What Doesn't Work:**
- ❌ Session token not being sent in subsequent requests
- ❌ All authenticated endpoints return 401
- ❌ Page possibly still reloading (need browser test to confirm)

## Test Instructions

**Please do this and report back:**

1. **Open test-forms.html**
   - Click all 3 submit buttons
   - Do they show alerts without reloading? ✅ or ❌

2. **Open index-new.html with Console (F12)**
   - Do you see these messages?
     ```
     [Auth] Auth.js loaded and functions registered
     [Dashboard] Dashboard.js loaded successfully  
     ```
   - Login with demo@greencompute.com / demo123
   - Does it show dashboard? ✅ or ❌
   - Click "Find Optimal Schedule"
   - Does page reload? ✅ or ❌
   - What console messages appear?

3. **Check Network Tab in F12**
   - After login, click a button
   - Find the /schedule request
   - Click on it → Headers tab
   - Does it show `Authorization: Bearer <token>`? ✅ or ❌

Report these 3 test results and I'll know exactly what to fix next!
