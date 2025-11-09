@echo off
echo ========================================
echo    AUTO INSTALL PYTHON 3.11 + PyQt6
echo ========================================
echo.

echo 1. Kiem tra Python hien tai...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Python da duoc cai dat
    python --version
) else (
    echo Python chua duoc cai dat
)

echo.
echo 2. Tai va cai dat Python 3.11...
echo Dang tai Python 3.11.8...

:: Tai Python 3.11.8
powershell -Command "& {Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.11.8/python-3.11.8-amd64.exe' -OutFile 'python-3.11.8-amd64.exe'}"

if exist python-3.11.8-amd64.exe (
    echo Da tai thanh cong Python 3.11.8
    echo Dang cai dat...
    
    :: Cai dat Python 3.11.8 voi cac tham so tu dong
    python-3.11.8-amd64.exe /quiet InstallAllUsers=1 PrependPath=1 Include_test=0
    
    echo Cho 30 giay de cai dat hoan tat...
    timeout /t 30 /nobreak >nul
    
    :: Xoa file cai dat
    del python-3.11.8-amd64.exe
    
    echo Cai dat Python 3.11.8 hoan tat!
) else (
    echo LOI: Khong the tai Python 3.11.8
    echo Vui long cai dat thu cong tu: https://www.python.org/downloads/release/python-3118/
    pause
    exit /b 1
)

echo.
echo 3. Kiem tra Python 3.11...
python --version
if %errorlevel% neq 0 (
    echo LOI: Python 3.11 chua duoc cai dat thanh cong
    echo Vui long cai dat thu cong
    pause
    exit /b 1
)

echo.
echo 4. Tao virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo LOI: Khong the tao virtual environment
    pause
    exit /b 1
)

echo.
echo 5. Kich hoat virtual environment...
call venv\Scripts\activate.bat

echo.
echo 6. Cap nhat pip...
python -m pip install --upgrade pip

echo.
echo 7. Cai dat PyQt6...
pip install PyQt6==6.6.1

echo.
echo 8. Kiem tra cai dat...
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

echo Ban co muon chay ung dung ngay bay gio? (Y/N)
set /p choice=
if /i "%choice%"=="Y" (
    echo Dang chay ung dung...
    python main.py
) else (
    echo Ung dung da san sang su dung!
)

pause
