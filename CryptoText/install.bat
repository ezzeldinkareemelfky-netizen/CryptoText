@echo off
echo CryptoText - Python Installation Script
echo ======================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    echo After installing Python, run this script again.
    echo.
    pause
    exit /b 1
)

echo Python is installed. Version:
python --version
echo.

REM Check if pip is available
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: pip is not available
    echo Please reinstall Python with pip included
    echo.
    pause
    exit /b 1
)

echo pip is available. Installing dependencies...
echo.

REM Install dependencies
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Failed to install dependencies
    echo Please check your internet connection and try again
    echo.
    pause
    exit /b 1
)

echo.
echo Installation complete!
echo.
echo To run the application:
echo 1. Double-click run.bat, OR
echo 2. Run: python app.py
echo.
echo The application will be available at: http://localhost:5000
echo.
pause
