@echo off
echo CryptoText - Alternative Run Script
echo ==================================
echo.

REM Try different Python commands
echo Checking for Python installation...

REM Try 'py' command first (Windows Python Launcher)
py --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Found Python via 'py' command:
    py --version
    echo.
    echo Running tests...
    py test_app.py
    echo.
    echo Starting CryptoText application...
    echo Open your browser and go to: http://localhost:5000
    echo.
    py app.py
    pause
    exit /b 0
)

REM Try 'python' command
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Found Python via 'python' command:
    python --version
    echo.
    echo Running tests...
    python test_app.py
    echo.
    echo Starting CryptoText application...
    echo Open your browser and go to: http://localhost:5000
    echo.
    python app.py
    pause
    exit /b 0
)

REM Try 'python3' command
python3 --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Found Python via 'python3' command:
    python3 --version
    echo.
    echo Running tests...
    python3 test_app.py
    echo.
    echo Starting CryptoText application...
    echo Open your browser and go to: http://localhost:5000
    echo.
    python3 app.py
    pause
    exit /b 0
)

echo.
echo ERROR: Python is not installed or not found in PATH
echo.
echo Please install Python from: https://www.python.org/downloads/
echo Make sure to check "Add Python to PATH" during installation
echo.
echo See INSTALL_PYTHON.md for detailed instructions
echo.
pause
exit /b 1
