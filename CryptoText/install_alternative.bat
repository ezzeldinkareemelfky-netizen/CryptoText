@echo off
echo CryptoText - Alternative Installation Script
echo ===========================================
echo.

REM Try different Python commands
echo Checking for Python installation...

REM Try 'py' command first (Windows Python Launcher)
py --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Found Python via 'py' command:
    py --version
    echo.
    echo Installing dependencies using 'py -m pip'...
    py -m pip install -r requirements.txt
    if %errorlevel% equ 0 (
        echo.
        echo Installation successful!
        echo.
        echo To run the application:
        echo 1. Double-click run_alternative.bat, OR
        echo 2. Run: py app.py
        echo.
        echo The application will be available at: http://localhost:5000
        echo.
        pause
        exit /b 0
    )
)

REM Try 'python' command
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Found Python via 'python' command:
    python --version
    echo.
    echo Installing dependencies using 'pip'...
    pip install -r requirements.txt
    if %errorlevel% equ 0 (
        echo.
        echo Installation successful!
        echo.
        echo To run the application:
        echo 1. Double-click run.bat, OR
        echo 2. Run: python app.py
        echo.
        echo The application will be available at: http://localhost:5000
        echo.
        pause
        exit /b 0
    )
)

REM Try 'python3' command
python3 --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Found Python via 'python3' command:
    python3 --version
    echo.
    echo Installing dependencies using 'pip3'...
    pip3 install -r requirements.txt
    if %errorlevel% equ 0 (
        echo.
        echo Installation successful!
        echo.
        echo To run the application:
        echo 1. Run: python3 app.py
        echo.
        echo The application will be available at: http://localhost:5000
        echo.
        pause
        exit /b 0
    )
)

echo.
echo ERROR: Python is not installed or not found in PATH
echo.
echo Please install Python from: https://www.python.org/downloads/
echo Make sure to check "" during installation
echo.
echo See INSTALL_PYTHON.md for detailed instructions
echo.
pause
exit /b 1
