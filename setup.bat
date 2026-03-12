@echo off
REM Colors and formatting
setlocal enabledelayedexpansion

echo.
echo ============================================
echo Lung Cancer Prediction - Setup Script
echo ============================================
echo.

REM Check Python installation
echo [1/4] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org
    pause
    exit /b 1
)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] Python %PYTHON_VERSION% found
echo.

REM Create virtual environment
echo [2/4] Setting up virtual environment...
if not exist "venv" (
    python -m venv venv
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment already exists
)
call venv\Scripts\activate.bat
echo.

REM Install requirements
echo [3/4] Installing dependencies...
python -m pip install --quiet --upgrade pip setuptools wheel
python -m pip install --quiet -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)
echo [OK] Dependencies installed
echo.

REM Check model file
echo [4/4] Verifying model file...
if not exist "best_model.hdf5" (
    echo Error: Model file 'best_model.hdf5' not found!
    echo Please ensure the model file is in the project root directory.
    pause
    exit /b 1
)
echo [OK] Model file found
echo.

echo ============================================
echo Setup completed successfully!
echo ============================================
echo.
echo To start the application, run:
echo   python app.py
echo.
echo The web interface will be available at:
echo   http://localhost:5000
echo.
pause
