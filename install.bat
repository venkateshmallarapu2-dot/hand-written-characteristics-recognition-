@echo off
echo ========================================
echo Installing Handwritten Character Recognition
echo ========================================
echo.

echo Step 1: Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Step 2: Installing TensorFlow...
pip install tensorflow==2.16.1

echo.
echo Step 3: Installing other dependencies...
pip install numpy==1.26.4
pip install matplotlib==3.8.3
pip install scikit-learn==1.4.1
pip install flask==3.0.2
pip install flask-cors==4.0.0
pip install pillow==10.2.0
pip install opencv-python==4.9.0.80
pip install jupyter==1.0.0
pip install emnist==0.0
pip install seaborn==0.13.2

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Train model: jupyter notebook
echo 2. Start backend: python backend\app.py
echo 3. Open frontend: frontend\index.html
echo.
pause
