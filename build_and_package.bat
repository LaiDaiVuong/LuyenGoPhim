@echo off
REM Build the executable with PyInstaller and then create an Inno Setup installer (if ISCC is available).

python -m pip install -r requirements.txt
python build_installer.py

IF EXIST dist\LuyenGoPhim.exe (
    echo Built dist\LuyenGoPhim.exe
    IF EXIST "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" (
        echo Running Inno Setup Compiler...
        "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
        echo Installer created in distribution\
    ) ELSE (
        echo Inno Setup not found. Please install Inno Setup and run:
        echo "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
    )
) ELSE (
    echo Build failed: dist\LuyenGoPhim.exe not found
)
