@echo off
echo ========================================
echo    QUICK SETUP PyQt6
echo ========================================
echo.

echo 1. Kiem tra Python...
python --version
if %errorlevel% neq 0 (
    echo LOI: Python chua duoc cai dat
    echo Vui long cai dat Python 3.11 truoc
    pause
    exit /b 1
)

echo.
echo 2. Tao virtual environment...
if not exist venv (
    python -m venv venv
    echo Da tao virtual environment
) else (
    echo Virtual environment da ton tai
)

echo.
echo 3. Kich hoat virtual environment...
call venv\Scripts\activate.bat

echo.
echo 4. Cap nhat pip...
python -m pip install --upgrade pip

echo.
echo 5. Cai dat PyQt6...
pip install PyQt6==6.6.1

echo.
echo 6. Kiem tra cai dat...
python -c "import PyQt6; print('PyQt6 version:', PyQt6.__version__)"

echo.
echo 7. Chay ung dung...
python main.py

pause
