# 📊 Daily Consistency Tracker

A simple and clean web application to track daily consistency, study time, video work, workouts, and overall productivity for students and content creators.

## 🎯 Features

- **Daily Consistency Tracking**: Log study time, video work, workouts, and day ratings
- **Star Rating System**: Rate your day from 1-5 stars with interactive UI
- **Recent Logs Display**: View your recent daily logs in a clean card layout
- **Simple Login**: Username-only authentication (no password required)
- **Blue Theme**: Clean, minimal, and professional design
- **MongoDB Storage**: All data stored securely in MongoDB

## 🛠️ Tech Stack

- **Frontend**: HTML, CSS, Vanilla JavaScript
- **Backend**: Python Flask
- **Database**: MongoDB
- **Styling**: Custom CSS with blue gradient theme

## 📁 Project Structure

```
consistency-tracker/
│
├── backend/
│   ├── app.py              # Flask application (main backend)
│   └── requirements.txt    # Python dependencies
│
└── frontend/
    ├── templates/
    │   ├── login.html      # Login page
    │   └── index.html      # Main tracker page
    │
    └── static/
        ├── css/
        │   └── style.css   # All styles (blue theme)
        │
        └── js/
            ├── login.js    # Login functionality
            └── app.js      # Main app functionality
```

## 🚀 How to Run Locally

### Prerequisites

1. **Python 3.7+** installed
2. **MongoDB** installed and running locally
3. **pip** (Python package manager)

### Step 1: Install MongoDB

**Option A: Local MongoDB (Traditional)**

**Windows:**
- Download MongoDB Community Server from [mongodb.com](https://www.mongodb.com/try/download/community)
- Install and start MongoDB service
- MongoDB will run on `mongodb://localhost:27017` by default

**Mac:**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

**Linux:**
```bash
sudo apt-get install mongodb
sudo systemctl start mongodb
```

**Option B: MongoDB Atlas (FREE Cloud Database - Recommended for Beginners!)**

No installation needed! Use MongoDB's free cloud service:

📖 **See detailed guide:** [MONGODB_ATLAS_SETUP.md](MONGODB_ATLAS_SETUP.md)

📊 **Visual guide:** [MONGODB_ATLAS_VISUAL_GUIDE.md](MONGODB_ATLAS_VISUAL_GUIDE.md)

**Quick steps:**
1. Sign up at [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)
2. Create FREE M0 cluster
3. Get connection string
4. Update `backend/app.py` line 18
5. Install: `pip install dnspython`

### Step 2: Install Python Dependencies

Navigate to the backend folder and install required packages:

```bash
cd consistency-tracker/backend
pip install -r requirements.txt
```

### Step 3: Run the Flask App

```bash
python app.py
```

The app will start on `http://localhost:5000`

### Step 4: Open in Browser

Open your web browser and go to:
```
http://localhost:5000
```

## 📝 How to Use

1. **Login**: Enter any username (no password needed) - a new user will be created automatically
2. **Fill Daily Log**: 
   - Date is auto-filled with today's date
   - Enter study time in minutes
   - Select video work stage (Script/Voice/Edit/Upload/None)
   - Select if you worked out (Yes/No)
   - Click stars to rate your day (1-5)
   - Add optional notes
3. **Save**: Click "Save Today's Log" button
4. **View Logs**: Scroll down to see your recent logs

## 🔧 Configuration

### Change MongoDB Connection

Edit `backend/app.py` line 18:

```python
app.config["MONGO_URI"] = "mongodb://localhost:27017/consistency_tracker"
```

Replace with your MongoDB connection string if using a remote database.

### Change Secret Key

Edit `backend/app.py` line 15:

```python
app.secret_key = 'your-secret-key-change-this-in-production'
```

Use a strong random string in production.

## 📊 Database Collections

The app creates these MongoDB collections automatically:

1. **users**: Stores usernames
2. **daily_logs**: Stores all daily consistency logs

## 🎨 Customization

### Change Color Theme

Edit `frontend/static/css/style.css`:

- Line 14-15: Background gradient
- Line 127-128: Button gradient
- Search for `#667eea` and `#764ba2` to change primary colors

### Add More Fields

1. Add HTML input in `frontend/templates/index.html`
2. Update form data collection in `frontend/static/js/app.js`
3. Update backend validation in `backend/app.py` (add_daily_log route)

## 🔮 Future Enhancements

Here are some ideas to extend this app:

1. **Analytics Dashboard**: Add charts with Chart.js to show weekly/monthly trends
2. **Content Upload Log**: Track YouTube/Instagram uploads separately
3. **Streak Counter**: Calculate and display consistency streaks
4. **Password Authentication**: Add proper password-based login
5. **Export Data**: Download logs as CSV/PDF
6. **Dark Mode**: Add theme toggle
7. **Mobile App**: Create React Native version
8. **Reminders**: Email/push notifications for daily logging

## 🐛 Troubleshooting

### MongoDB Connection Error

**Error**: `pymongo.errors.ServerSelectionTimeoutError`

**Solution**: Make sure MongoDB is running:
```bash
# Windows
net start MongoDB

# Mac/Linux
sudo systemctl start mongodb
```

### Port Already in Use

**Error**: `Address already in use`

**Solution**: Change port in `backend/app.py` line 143:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```

### Module Not Found

**Error**: `ModuleNotFoundError: No module named 'flask'`

**Solution**: Install dependencies:
```bash
pip install -r backend/requirements.txt
```

## 📄 License

This project is open source and available for personal use.

## 👨‍💻 Developer Notes

- **Beginner Friendly**: Code is heavily commented for learning
- **No Complex Frameworks**: Pure vanilla JavaScript, no React/Vue
- **Simple Backend**: Flask with minimal complexity
- **Production Ready**: Can be deployed to Heroku, PythonAnywhere, or AWS

---

**Happy Tracking! Stay Consistent! 🎯**
