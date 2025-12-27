# 🚀 INSTALL MONGODB - SUPER SIMPLE GUIDE

## ⚡ Quick Install (5 minutes)

### **Step 1: Download MongoDB**

1. **Open this link in your browser:**
   ```
   https://www.mongodb.com/try/download/community
   ```

2. **Select:**
   - Version: `7.0.14 (current)`
   - Platform: `Windows`
   - Package: `msi`

3. **Click "Download"**

---

### **Step 2: Install MongoDB**

1. **Run the downloaded `.msi` file**

2. **Click "Next"** through the installer

3. **Choose "Complete" installation** (default)

4. **IMPORTANT:** Check the box that says:
   - ✅ **"Install MongoDB as a Service"**
   - ✅ **"Run service as Network Service user"**

5. **Uncheck** "Install MongoDB Compass" (we don't need it)

6. **Click "Install"**

7. **Wait 2-3 minutes** for installation

8. **Click "Finish"**

---

### **Step 3: Verify MongoDB is Running**

Open PowerShell and run:

```powershell
sc query MongoDB
```

You should see:
```
STATE: 4 RUNNING
```

If it says "STOPPED", start it:

```powershell
net start MongoDB
```

---

### **Step 4: Run Your App!**

Once MongoDB is installed and running:

```powershell
cd c:\Users\bhara\anti_gravity\consistency-tracker\backend
python app.py
```

Then open your browser to:
```
http://localhost:5000
```

---

## ✅ That's It!

After MongoDB is installed:
1. ✅ MongoDB will run automatically
2. ✅ Your app will connect to it
3. ✅ Everything will work!

---

## 🆘 Need Help?

If you get stuck:
1. Make sure you checked "Install as a Service" during installation
2. Run `net start MongoDB` if it's not running
3. Restart your computer if needed

---

**Download MongoDB now and follow the steps above!** 😊

**After installation, just run `python app.py` and your app will work!**
