# 🚀 Quick GitHub Upload - Cheat Sheet

## ⚡ Fastest Method (Automated)

```powershell
cd "d:\github projects\noida_carbon_project"
.\scripts\powershell\UPLOAD_TO_GITHUB.ps1
```

Follow the on-screen instructions!

---

## 📝 Manual Method (5 Commands)

### Step 1: Initialize Git
```powershell
cd "d:\github projects\noida_carbon_project"
git init
git config user.name "Your Name"
git config user.email "your@email.com"
```

### Step 2: Commit Files
```powershell
git add .
git commit -m "Initial commit: GreenCompute Platform"
```

### Step 3: Create GitHub Repo
Go to: https://github.com/new
- Name: `noida_carbon_project`
- **Don't** add README or .gitignore

### Step 4: Connect & Push
```powershell
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/noida_carbon_project.git
git branch -M main
git push -u origin main
```

---

## 🔑 Authentication

**Username:** Your GitHub username  
**Password:** Use **Personal Access Token**

**Get token:**
1. Go to: https://github.com/settings/tokens
2. Generate new token (classic)
3. Select `repo` scope
4. Copy and use as password

---

## 🔄 Future Updates

```powershell
# After making changes
git add .
git commit -m "Your update message"
git push
```

---

## ✅ Success Check

Your repo URL:
```
https://github.com/YOUR_USERNAME/noida_carbon_project
```

Should show:
- ✅ README.md displayed
- ✅ All folders visible
- ✅ Green checkmark with commit
- ✅ 50+ files uploaded

---

## 🆘 Quick Fixes

**Git not found?**
Download: https://git-scm.com/download/win

**Authentication failed?**
Use Personal Access Token (not password)

**Repository exists?**
```powershell
git remote remove origin
git remote add origin NEW_URL
git push -u origin main
```

---

## 📚 Full Guide

Read: `GITHUB_UPLOAD_GUIDE.md`
