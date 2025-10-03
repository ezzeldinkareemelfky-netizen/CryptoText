@echo off
echo Checking Python Installation...
echo ==============================
echo.

echo Trying 'python' command:
python --version
if %errorlevel% equ 0 (
    echo ✅ Python found via 'python' command
    echo.
    echo Trying 'pip' command:
    pip --version
    if %errorlevel% equ 0 (
        echo ✅ pip is working
        echo.
        echo Python installation is complete!
        echo You can now run install.bat
    ) else (
        echo ❌ pip not found
    )
) else (
    echo ❌ Python not found via 'python' command
    echo.
    echo Trying 'py' command:
    py --version
    if %errorlevel% equ 0 (
        echo ✅ Python found via 'py' command
        echo.
        echo Trying 'py -m pip' command:
        py -m pip --version
        if %errorlevel% equ 0 (
            echo ✅ pip is working via 'py -m pip'
            echo.
            echo Python installation is complete!
            echo You can now run install_alternative.bat
        ) else (
            echo ❌ pip not working
        )
    ) else (
        echo ❌ Python not found
        echo.
        echo Please install Python from: https://www.python.org/downloads/
        echo Make sure to check "Add Python to PATH" during installation
    )
)

REM Adding Python Scripts path to the system PATH
setx PATH "C:\Users\A\AppData\Local\Programs\Python\Python39;C:\Users\A\AppData\Local\Programs\Python\Python39"

REM Verifying Python installation
python --version
if %ERRORLEVEL% neq 0 (
    echo Python is not installed or not added to PATH.
    exit /b 1
)

echo Python is installed and configured correctly.

echo.
pause
