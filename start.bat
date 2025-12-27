@echo off
REM Daily Consistency Tracker - Windows Startup Script
REM This script starts the Flask application

echo ========================================
echo   Daily Consistency Tracker
echo   Starting Flask Server...
echo ========================================
echo.

REM Check if MongoDB is running
echo [1/3] Checking MongoDB...
sc query MongoDB | find "RUNNING" >nul
if errorlevel 1 (
    echo WARNING: MongoDB service is not running!
    echo Please start MongoDB with: net start MongoDB
    echo.
    pause
    exit /b 1
)
echo MongoDB is running ✓
echo.

REM Navigate to backend directory
cd /d "%~dp0backend"

REM Check if virtual environment exists
if exist venv (
    echo [2/3] Activating virtual environment...
    call venv\Scripts\activate
) else (
    echo [2/3] No virtual environment found, using global Python
)
echo.

REM Start Flask app
echo [3/3] Starting Flask application...
echo.
echo ========================================
echo   Server will start on:
echo   http://localhost:5000
echo ========================================
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
