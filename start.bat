@echo off
echo =========================================
echo Starting AI Test Case Generator Server...
echo =========================================

cd /d "%~dp0"

echo [1/2] Installing requirements...
pip install -r backend\requirements.txt

echo [2/2] Starting FastAPI Server...
start /B python backend\main.py

echo.
echo Server is running on http://localhost:8000
echo You can now open frontend\index.html in your browser!
echo.
pause
