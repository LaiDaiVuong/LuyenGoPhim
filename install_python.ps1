# Script tự động cài đặt Python 3.11 và PyQt6
Write-Host "========================================" -ForegroundColor Green
Write-Host "   AUTO INSTALL PYTHON 3.11 + PyQt6" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

# Kiểm tra Python hiện tại
Write-Host "1. Kiểm tra Python hiện tại..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>$null
    if ($pythonVersion) {
        Write-Host "Python đã được cài đặt: $pythonVersion" -ForegroundColor Green
    } else {
        Write-Host "Python chưa được cài đặt" -ForegroundColor Red
    }
} catch {
    Write-Host "Python chưa được cài đặt" -ForegroundColor Red
}

Write-Host ""
Write-Host "2. Tải Python 3.11.8..." -ForegroundColor Yellow

# Tải Python 3.11.8
$pythonUrl = "https://www.python.org/ftp/python/3.11.8/python-3.11.8-amd64.exe"
$pythonInstaller = "python-3.11.8-amd64.exe"

try {
    Write-Host "Đang tải Python 3.11.8..."
    Invoke-WebRequest -Uri $pythonUrl -OutFile $pythonInstaller -UseBasicParsing
    Write-Host "Đã tải thành công Python 3.11.8" -ForegroundColor Green
} catch {
    Write-Host "Lỗi khi tải Python 3.11.8: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "3. Cài đặt Python 3.11.8..." -ForegroundColor Yellow

# Cài đặt Python với tham số tự động
try {
    $process = Start-Process -FilePath $pythonInstaller -ArgumentList "/quiet", "InstallAllUsers=1", "PrependPath=1", "Include_test=0" -Wait -PassThru
    
    if ($process.ExitCode -eq 0) {
        Write-Host "Cài đặt Python 3.11.8 thành công!" -ForegroundColor Green
    } else {
        Write-Host "Cài đặt Python 3.11.8 thất bại với mã lỗi: $($process.ExitCode)" -ForegroundColor Red
    }
} catch {
    Write-Host "Lỗi khi cài đặt Python: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

# Xóa file cài đặt
Remove-Item $pythonInstaller -Force

Write-Host ""
Write-Host "4. Cập nhật PATH..." -ForegroundColor Yellow

# Cập nhật PATH cho session hiện tại
$env:PATH = [System.Environment]::GetEnvironmentVariable("PATH", "Machine") + ";" + [System.Environment]::GetEnvironmentVariable("PATH", "User")

Write-Host ""
Write-Host "5. Kiểm tra Python 3.11..." -ForegroundColor Yellow

# Kiểm tra Python sau khi cài đặt
try {
    $pythonVersion = python --version 2>$null
    if ($pythonVersion) {
        Write-Host "Python đã được cài đặt: $pythonVersion" -ForegroundColor Green
    } else {
        Write-Host "Python chưa sẵn sàng, vui lòng khởi động lại PowerShell" -ForegroundColor Yellow
    }
} catch {
    Write-Host "Python chưa sẵn sàng, vui lòng khởi động lại PowerShell" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "6. Tạo virtual environment..." -ForegroundColor Yellow

try {
    python -m venv venv
    Write-Host "Đã tạo virtual environment" -ForegroundColor Green
} catch {
    Write-Host "Lỗi khi tạo virtual environment: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "7. Kích hoạt virtual environment và cài đặt PyQt6..." -ForegroundColor Yellow

try {
    & ".\venv\Scripts\Activate.ps1"
    python -m pip install --upgrade pip
    pip install PyQt6==6.6.1
    Write-Host "Đã cài đặt PyQt6 thành công!" -ForegroundColor Green
} catch {
    Write-Host "Lỗi khi cài đặt PyQt6: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "8. Kiểm tra cài đặt..." -ForegroundColor Yellow

try {
    python -c "import PyQt6; print('PyQt6 version:', PyQt6.__version__)"
    Write-Host "PyQt6 đã được cài đặt thành công!" -ForegroundColor Green
} catch {
    Write-Host "Lỗi khi kiểm tra PyQt6: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "   CÀI ĐẶT HOÀN TẤT!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Để chạy ứng dụng:" -ForegroundColor Cyan
Write-Host "1. Kích hoạt virtual environment: .\venv\Scripts\Activate.ps1" -ForegroundColor Cyan
Write-Host "2. Chạy ứng dụng: python main.py" -ForegroundColor Cyan
Write-Host ""

$runApp = Read-Host "Bạn có muốn chạy ứng dụng ngay bây giờ? (Y/N)"
if ($runApp -eq "Y" -or $runApp -eq "y") {
    Write-Host "Đang chạy ứng dụng..." -ForegroundColor Green
    python main.py
} else {
    Write-Host "Ứng dụng đã sẵn sàng sử dụng!" -ForegroundColor Green
}
