@echo off
echo Creating new distribution package...

rem Clean up old distribution
if exist distribution rmdir /s /q distribution

rem Create distribution directory
mkdir distribution
mkdir distribution\LuyenGoPhim

rem Copy executable
echo Copying executable...
copy dist\LuyenGoPhim.exe distribution\LuyenGoPhim\

rem Copy data folder
echo Copying data folder...
xcopy /E /I /Y data distribution\LuyenGoPhim\data

rem Copy sounds folder
echo Copying sounds folder...
xcopy /E /I /Y sounds distribution\LuyenGoPhim\sounds

rem Create desktop shortcut
echo Creating shortcut...
echo Set oWS = WScript.CreateObject("WScript.Shell") > CreateShortcut.vbs
echo sLinkFile = "distribution\LuyenGoPhim.lnk" >> CreateShortcut.vbs
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> CreateShortcut.vbs
echo oLink.TargetPath = "%CD%\distribution\LuyenGoPhim\LuyenGoPhim.exe" >> CreateShortcut.vbs
echo oLink.WorkingDirectory = "%CD%\distribution\LuyenGoPhim" >> CreateShortcut.vbs
echo oLink.IconLocation = "%CD%\icon.ico" >> CreateShortcut.vbs
echo oLink.Save >> CreateShortcut.vbs
cscript CreateShortcut.vbs /nologo
del CreateShortcut.vbs

rem Create README file
echo Creating README...
echo LuyenGoPhim - Phan mem luyen go phim > distribution\README.txt
echo. >> distribution\README.txt
echo Cach cai dat: >> distribution\README.txt
echo 1. Sao chep toan bo thu muc LuyenGoPhim vao vi tri mong muon >> distribution\README.txt
echo 2. Chay file LuyenGoPhim.exe de bat dau >> distribution\README.txt
echo 3. Co the tao shortcut tren desktop bang cach copy file LuyenGoPhim.lnk >> distribution\README.txt
echo. >> distribution\README.txt
echo Phien ban: v2.2 >> distribution\README.txt
echo Ngay tao: %date% >> distribution\README.txt

echo.
echo ========================================
echo Distribution package created successfully!
echo Location: %CD%\distribution
echo ========================================
echo.
echo Noi dung package:
dir distribution\LuyenGoPhim
echo.
echo Size of executable:
dir distribution\LuyenGoPhim\LuyenGoPhim.exe
echo.
pause