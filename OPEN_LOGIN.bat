@echo off
echo ========================================
echo Opening Login Page
echo ========================================
echo.

echo Checking if server is running...
curl -s http://localhost:5000/api >nul 2>&1
if errorlevel 1 (
    echo ❌ Server is not running!
    echo.
    echo Starting demo server...
    start "Character Recognition Server" cmd /k python backend/demo_server.py
    echo.
    echo Waiting for server to start...
    timeout /t 3 /nobreak >nul
)

echo ✅ Server is running
echo.
echo Opening login page...
start http://localhost:5000/login
echo.
echo ✅ Login page opened!
echo.
echo 🔑 Demo Credentials:
echo    Username: demo
echo    Password: demo123
echo.
echo Or click "Continue as Guest" for demo mode
echo.

pause
