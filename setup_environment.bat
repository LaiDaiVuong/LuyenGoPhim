@echo off
echo ========================================
echo    Setup Python 3.11 + PyQt6 Environment
echo ========================================
echo.

echo 1. Kiem tra Python version...
python --version
if %errorlevel% neq 0 (
    echo LOI: Python chua duoc cai dat hoac khong co trong PATH
    echo Vui long cai dat Python 3.11 truoc
    pause
    exit /b 1
)

echo.
echo 2. Tao virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo LOI: Khong the tao virtual environment
    pause
    exit /b 1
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
echo ========================================
echo    CAI DAT HOAN TAT!
echo ========================================
echo.
echo De chay ung dung:
echo 1. Kich hoat virtual environment: venv\Scripts\activate
echo 2. Chay ung dung: python main.py
echo.

pause
