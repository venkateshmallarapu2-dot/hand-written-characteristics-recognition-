@echo off
echo ========================================
echo Character Recognition - Status Check
echo ========================================
echo.

echo [1/5] Checking Python...
python --version 2>nul
if errorlevel 1 (
    echo ❌ Python not found
    echo    Install Python from: https://www.python.org/downloads/
) else (
    echo ✅ Python installed
)
echo.

echo [2/5] Checking pip...
pip --version 2>nul
if errorlevel 1 (
    echo ❌ pip not found
) else (
    echo ✅ pip installed
)
echo.

echo [3/5] Checking required packages...
python -c "import tensorflow" 2>nul
if errorlevel 1 (
    echo ❌ TensorFlow not installed
    echo    Run: pip install -r requirements.txt
) else (
    echo ✅ TensorFlow installed
)

python -c "import flask" 2>nul
if errorlevel 1 (
    echo ❌ Flask not installed
) else (
    echo ✅ Flask installed
)

python -c "import emnist" 2>nul
if errorlevel 1 (
    echo ❌ EMNIST not installed
) else (
    echo ✅ EMNIST installed
)
echo.

echo [4/5] Checking trained model...
if exist "models\character_recognition_model.h5" (
    echo ✅ Model found: models\character_recognition_model.h5
) else (
    echo ❌ Model not found
    echo    Train the model: python train_simple.py
)
echo.

echo [5/5] Checking backend files...
if exist "backend\app.py" (
    echo ✅ Backend found
) else (
    echo ❌ Backend not found
)
echo.

echo ========================================
echo Summary
echo ========================================
echo.
if exist "models\character_recognition_model.h5" (
    echo ✅ Ready for REAL predictions!
    echo    Run: python backend/app.py
) else (
    echo ⚠️  Model not trained yet
    echo.
    echo Option 1: Quick Demo ^(no training^)
    echo    Run: RUN_DEMO_MODE.bat
    echo.
    echo Option 2: Full Setup ^(real predictions^)
    echo    Run: SETUP_AND_RUN.bat
)
echo.

pause
