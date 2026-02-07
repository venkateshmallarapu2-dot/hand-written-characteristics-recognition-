@echo off
echo ========================================
echo Opening Character Recognition App
echo ========================================
echo.

echo Checking if server is running...
curl -s http://localhost:5000/api >nul 2>&1
if errorlevel 1 (
    echo ❌ Server is not running!
    echo.
    echo Starting demo server...
    start "Character Recognition Server" cmd /k python backend/app_no_tensorflow.py
    echo.
    echo Waiting for server to start...
    timeout /t 3 /nobreak >nul
)

echo ✅ Server is running
echo.
echo Opening browser...
start http://localhost:5000
echo.
echo ✅ App opened in browser!
echo.
echo If the page doesn't load:
echo 1. Wait a few seconds and refresh
echo 2. Check that the server window is open
echo 3. Try: http://127.0.0.1:5000
echo.

pause
