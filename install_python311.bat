@echo off
echo ========================================
echo    Cai dat Python 3.11 va PyQt6
echo ========================================
echo.

echo 1. Kiem tra Python hien tai...
python --version 2>nul
if %errorlevel% neq 0 (
    echo Python chua duoc cai dat hoac khong co trong PATH
) else (
    echo Python da duoc cai dat
)

echo.
echo 2. Huong dan cai dat Python 3.11:
echo    - Truy cap: https://www.python.org/downloads/release/python-3118/
echo    - Tai file: Windows installer (64-bit)
echo    - Chay file cai dat
echo    - QUAN TRONG: Tich vao "Add Python to PATH"
echo    - Chon "Install Now"
echo.

echo 3. Sau khi cai dat Python 3.11, chay lenh sau:
echo    python -m venv venv
echo    venv\Scripts\activate
echo    pip install PyQt6
echo.

echo 4. Kich hoat virtual environment va chay ung dung:
echo    venv\Scripts\activate
echo    python main.py
echo.

pause
