@echo off
REM Startup script for Windows
REM This script sets up and runs the AI Symptom Analysis Chatbot

echo.
echo ============================================
echo  AI Symptom Analysis Chatbot - Windows
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo ✓ Python found
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo ✓ Virtual environment created
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo.
echo Installing dependencies (this may take a few minutes on first run)...
pip install -q -r requirements.txt
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)
echo ✓ Dependencies installed
echo.

REM Check if .env exists, if not create it from example
if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env >nul
    echo ✓ .env file created
    echo.
)

REM Run the application
echo.
echo ============================================
echo  Starting Flask Application...
echo ============================================
echo.
echo Open your browser and go to:
echo   http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
