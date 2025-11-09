@echo off
echo Building LuyenGoPhim application with PyInstaller...

rem Activate virtual environment
call .venv\Scripts\activate.bat

rem Build with PyInstaller
.venv\Scripts\pyinstaller.exe ^
    --name=LuyenGoPhim ^
    --onefile ^
    --windowed ^
    --add-data=data;data ^
    --add-data=sounds;sounds ^
    --icon=icon.ico ^
    --hidden-import=PyQt5 ^
    --hidden-import=PyQt5.QtCore ^
    --hidden-import=PyQt5.QtGui ^
    --hidden-import=PyQt5.QtWidgets ^
    --clean ^
    --noconsole ^
    main.py

echo Build completed!
echo Executable file is located in dist\LuyenGoPhim.exe

pause