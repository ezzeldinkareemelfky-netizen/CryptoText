@echo off
echo CryptoText - Starting Application
echo ================================
echo.
echo Installing Python dependencies...
pip install -r requirements.txt
echo.
echo Running tests...
python test_app.py
echo.
echo Starting CryptoText application...
echo Open your browser and go to: http://localhost:5000
echo.
python app.py
pause
