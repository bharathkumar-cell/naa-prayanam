"""
Daily Consistency Tracker - Flask Backend with SQLite
A simple Flask app to track daily consistency for students and content creators
"""

from flask import Flask, render_template, request, jsonify, session
from datetime import datetime
import sqlite3
import os
import json

# Initialize Flask app
app = Flask(__name__, 
            template_folder='../frontend/templates',
            static_folder='../frontend/static')

# Secret key for session management (change this in production!)
app.secret_key = 'your-secret-key-change-this-in-production'

# Database Configuration
DATABASE = 'consistency_tracker.db'

def get_db():
    """Get database connection"""
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row  # Return rows as dictionaries
    return db

def init_db():
    """Initialize database with tables"""
    db = get_db()
    cursor = db.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create daily_logs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS daily_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            date TEXT NOT NULL,
            study_time INTEGER NOT NULL,
            playing_time INTEGER NOT NULL,
            screen_time INTEGER NOT NULL,
            video_work TEXT NOT NULL,
            workout TEXT NOT NULL,
            day_rating INTEGER NOT NULL,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(username, date)
        )
    ''')
    
    db.commit()
    db.close()

# Initialize database on startup
init_db()


# ============================================
# ROUTES - Web Pages
# ============================================

@app.route('/')
def index():
    """Home page - Daily Consistency Tracker"""
    # Check if user is logged in
    if 'username' not in session:
        return render_template('login.html')
    return render_template('index.html', username=session['username'])


@app.route('/login', methods=['GET'])
def login_page():
    """Login page"""
    return render_template('login.html')


# ============================================
# API ROUTES - Backend Logic
# ============================================

@app.route('/api/login', methods=['POST'])
def login():
    """Simple login - username only (no password for now)"""
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        
        if not username:
            return jsonify({'success': False, 'message': 'Username is required'}), 400
        
        db = get_db()
        cursor = db.cursor()
        
        # Check if user exists, if not create new user
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        
        if not user:
            # Create new user
            cursor.execute('INSERT INTO users (username) VALUES (?)', (username,))
            db.commit()
        
        db.close()
        
        # Set session
        session['username'] = username
        
        return jsonify({'success': True, 'message': 'Login successful'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/logout', methods=['POST'])
def logout():
    """Logout user"""
    session.pop('username', None)
    return jsonify({'success': True, 'message': 'Logged out successfully'})


@app.route('/api/add_daily_log', methods=['POST'])
def add_daily_log():
    """Save daily consistency log to SQLite"""
    try:
        # Check if user is logged in
        if 'username' not in session:
            return jsonify({'success': False, 'message': 'Not logged in'}), 401
        
        # Get data from request
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['date', 'study_time', 'playing_time', 'screen_time', 'video_work', 'workout', 'day_rating']
        for field in required_fields:
            if field not in data:
                return jsonify({'success': False, 'message': f'Missing field: {field}'}), 400
        
        db = get_db()
        cursor = db.cursor()
        
        # Check if log already exists for this date
        cursor.execute(
            'SELECT id FROM daily_logs WHERE username = ? AND date = ?',
            (session['username'], data['date'])
        )
        existing_log = cursor.fetchone()
        
        if existing_log:
            # Update existing log
            cursor.execute('''
                UPDATE daily_logs 
                SET study_time = ?, playing_time = ?, screen_time = ?,
                    video_work = ?, workout = ?, day_rating = ?, notes = ?
                WHERE username = ? AND date = ?
            ''', (
                int(data['study_time']),
                int(data['playing_time']),
                int(data['screen_time']),
                data['video_work'],
                data['workout'],
                int(data['day_rating']),
                data.get('notes', ''),
                session['username'],
                data['date']
            ))
            message = 'Daily log updated successfully'
        else:
            # Insert new log
            cursor.execute('''
                INSERT INTO daily_logs 
                (username, date, study_time, playing_time, screen_time, video_work, workout, day_rating, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                session['username'],
                data['date'],
                int(data['study_time']),
                int(data['playing_time']),
                int(data['screen_time']),
                data['video_work'],
                data['workout'],
                int(data['day_rating']),
                data.get('notes', '')
            ))
            message = 'Daily log saved successfully'
        
        db.commit()
        db.close()
        
        return jsonify({'success': True, 'message': message})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/get_logs', methods=['GET'])
def get_logs():
    """Get all daily logs for the logged-in user"""
    try:
        # Check if user is logged in
        if 'username' not in session:
            return jsonify({'success': False, 'message': 'Not logged in'}), 401
        
        db = get_db()
        cursor = db.cursor()
        
        # Get all logs for this user, sorted by date (newest first)
        cursor.execute('''
            SELECT date, study_time, playing_time, screen_time, video_work, workout, day_rating, notes
            FROM daily_logs 
            WHERE username = ?
            ORDER BY date DESC
        ''', (session['username'],))
        
        rows = cursor.fetchall()
        
        # Convert rows to list of dictionaries
        logs = []
        for row in rows:
            logs.append({
                'date': row['date'],
                'study_time': row['study_time'],
                'playing_time': row['playing_time'],
                'screen_time': row['screen_time'],
                'video_work': row['video_work'],
                'workout': row['workout'],
                'day_rating': row['day_rating'],
                'notes': row['notes']
            })
        
        db.close()
        
        return jsonify({'success': True, 'logs': logs})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/get_suggestions', methods=['GET'])
def get_suggestions():
    """Get AI-powered suggestions based on user's habits"""
    try:
        # Check if user is logged in
        if 'username' not in session:
            return jsonify({'success': False, 'message': 'Not logged in'}), 401
        
        db = get_db()
        cursor = db.cursor()
        
        # Get last 7 days of logs
        cursor.execute('''
            SELECT study_time, playing_time, screen_time, workout, day_rating
            FROM daily_logs 
            WHERE username = ?
            ORDER BY date DESC
            LIMIT 7
        ''', (session['username'],))
        
        rows = cursor.fetchall()
        db.close()
        
        if not rows:
            return jsonify({
                'success': True,
                'suggestions': {
                    'good_habits': [],
                    'needs_improvement': [],
                    'tips': [{
                        'text': 'Start tracking your daily habits to get personalized insights!',
                        'icon': '🚀'
                    }]
                }
            })
        
        # Calculate averages
        total_days = len(rows)
        avg_study = sum(row['study_time'] for row in rows) / total_days
        avg_playing = sum(row['playing_time'] for row in rows) / total_days
        avg_screen = sum(row['screen_time'] for row in rows) / total_days
        avg_rating = sum(row['day_rating'] for row in rows) / total_days
        workout_days = sum(1 for row in rows if row['workout'] == 'Yes')
        
        good_habits = []
        needs_improvement = []
        tips = []
        
        # Analyze study time
        if avg_study >= 120:
            good_habits.append({
                'text': f'Excellent! You\'re averaging {int(avg_study)} minutes of study time daily',
                'icon': '📚'
            })
        elif avg_study >= 60:
            good_habits.append({
                'text': f'Good progress! {int(avg_study)} minutes of daily study',
                'icon': '📖'
            })
        else:
            needs_improvement.append({
                'text': f'Study time is low at {int(avg_study)} min/day. Try adding 30 more minutes',
                'icon': '⚠️'
            })
            tips.append({
                'text': 'Try the Pomodoro technique: 25 min study, 5 min break',
                'icon': '⏰'
            })
        
        # Analyze screen time
        if avg_screen <= 120:
            good_habits.append({
                'text': f'Fantastic! Your screen time is well controlled at {int(avg_screen)} min/day',
                'icon': '✨'
            })
        elif avg_screen <= 180:
            good_habits.append({
                'text': f'Screen time is reasonable at {int(avg_screen)} min/day',
                'icon': '👍'
            })
        elif avg_screen <= 300:
            needs_improvement.append({
                'text': f'Screen time is getting high at {int(avg_screen)} min/day. Try reducing by 30 minutes',
                'icon': '📱'
            })
        else:
            needs_improvement.append({
                'text': f'Screen time is very high at {int(avg_screen)} min/day. Consider reducing by 1 hour',
                'icon': '🚨'
            })
            tips.append({
                'text': 'Use app blockers during study hours to reduce distractions',
                'icon': '🔒'
            })
        
        # Analyze playing time
        if 30 <= avg_playing <= 90:
            good_habits.append({
                'text': f'Perfect balance! {int(avg_playing)} min/day of recreation is healthy',
                'icon': '⚽'
            })
        elif avg_playing < 30:
            tips.append({
                'text': 'Don\'t forget to take breaks! 30-60 min of recreation helps productivity',
                'icon': '🎮'
            })
        else:
            needs_improvement.append({
                'text': f'Playing time is high at {int(avg_playing)} min/day. Balance is key!',
                'icon': '⚠️'
            })
        
        # Analyze workout consistency
        if workout_days >= 5:
            good_habits.append({
                'text': f'Amazing! You\'ve worked out {workout_days} days this week',
                'icon': '💪'
            })
        elif workout_days >= 3:
            good_habits.append({
                'text': f'Good job! {workout_days} workout days this week',
                'icon': '🏃'
            })
        else:
            needs_improvement.append({
                'text': f'Only {workout_days} workout days this week. Try to reach 3-5 days',
                'icon': '⚠️'
            })
            tips.append({
                'text': 'Start with 10-minute walks. Small steps lead to big changes!',
                'icon': '🚶'
            })
        
        # Analyze day rating
        if avg_rating >= 4:
            good_habits.append({
                'text': f'You\'re feeling great! Average rating: {avg_rating:.1f}/5',
                'icon': '😊'
            })
        elif avg_rating < 3:
            tips.append({
                'text': 'Focus on one habit at a time. Small wins build momentum!',
                'icon': '🎯'
            })
        
        # Pattern-based insights
        if avg_study > 90 and avg_screen < 200:
            tips.append({
                'text': 'Your best study days are when screen time is low. Keep it up!',
                'icon': '💡'
            })
        
        if workout_days >= 4 and avg_rating >= 4:
            good_habits.append({
                'text': 'Exercise is boosting your mood! Keep the momentum going',
                'icon': '🌟'
            })
        
        return jsonify({
            'success': True,
            'suggestions': {
                'good_habits': good_habits,
                'needs_improvement': needs_improvement,
                'tips': tips
            }
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


# ============================================
# RUN APP
# ============================================

if __name__ == '__main__':
    # Get port from environment variable (for deployment) or use 5000 for local
    port = int(os.getenv('PORT', 5000))
    
    # Run Flask app
    # Debug mode is off for production deployment
    app.run(debug=False, host='0.0.0.0', port=port)
