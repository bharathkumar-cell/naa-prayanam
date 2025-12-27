# 🚀 Quick Start Guide

## Step-by-Step Setup (5 minutes)

### 1️⃣ Install MongoDB

**Windows:**
```powershell
# Download from: https://www.mongodb.com/try/download/community
# After installation, MongoDB should start automatically
# Verify it's running:
mongod --version
```

**Alternative - Use MongoDB Atlas (Free Cloud Database):**
- Go to [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)
- Create free account
- Create a free cluster
- Get connection string and update `backend/app.py` line 18

### 2️⃣ Install Python Dependencies

```powershell
cd consistency-tracker\backend
pip install -r requirements.txt
```

### 3️⃣ Run the App

```powershell
python app.py
```

You should see:
```
* Running on http://0.0.0.0:5000
* Debug mode: on
```

### 4️⃣ Open in Browser

Go to: **http://localhost:5000**

### 5️⃣ Start Tracking!

1. Enter any username (e.g., "john")
2. Fill in your daily log
3. Click stars to rate your day
4. Click "Save Today's Log"

---

## 📋 Project Files Overview

| File | Purpose |
|------|---------|
| `backend/app.py` | Flask server with all API routes |
| `backend/requirements.txt` | Python packages needed |
| `frontend/templates/login.html` | Login page |
| `frontend/templates/index.html` | Main tracker page |
| `frontend/static/css/style.css` | All styling (blue theme) |
| `frontend/static/js/login.js` | Login functionality |
| `frontend/static/js/app.js` | Main app logic |

---

## 🎯 What You Can Track

- ✅ **Study Time** - Minutes spent studying
- ✅ **Video Work** - Script/Voice/Edit/Upload stage
- ✅ **Workout** - Yes/No
- ✅ **Day Rating** - 1-5 stars
- ✅ **Notes** - Any thoughts about the day

---

## 🔧 Common Issues

**MongoDB not running?**
```powershell
# Windows - Start MongoDB service
net start MongoDB
```

**Port 5000 already in use?**
- Change port in `backend/app.py` line 143 to `5001`

**Can't install packages?**
```powershell
# Try with admin privileges or use:
pip install --user -r requirements.txt
```

---

## 🎨 Customize

**Change colors:** Edit `frontend/static/css/style.css`
- Line 14: Background gradient
- Line 127: Button colors

**Add fields:** 
1. Add HTML input in `index.html`
2. Update JavaScript in `app.js`
3. Update backend in `app.py`

---

**Need help? Check the full README.md for detailed documentation!**
