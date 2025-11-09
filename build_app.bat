@echo off
echo Building LuyenGoPhim application...
call .venv\Scripts\activate.bat
"%~dp0.venv\Scripts\python.exe" build_installer.py
echo Build complete! Check the dist folder for the executable.
pause