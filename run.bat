@echo off
REM Colors and formatting
setlocal enabledelayedexpansion

echo.
echo Starting Lung Cancer Prediction Server...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Virtual environment not found. Running setup...
    call setup.bat
)

REM Activate virtual environment
call venv\Scripts\activate.bat

echo Flask server is running!
echo.
echo Web Interface: http://localhost:5000
echo API Health: http://localhost:5000/health
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run the Flask app
python app.py
