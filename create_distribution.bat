@echo off
echo Creating distribution package...

rem Create distribution directory
mkdir distribution
mkdir distribution\LuyenGoPhim

rem Copy executable and data
copy dist\LuyenGoPhim.exe distribution\LuyenGoPhim\
xcopy /E /I data distribution\LuyenGoPhim\data

rem Create shortcuts
echo Set oWS = WScript.CreateObject("WScript.Shell") > CreateShortcut.vbs
echo sLinkFile = "distribution\LuyenGoPhim.lnk" >> CreateShortcut.vbs
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> CreateShortcut.vbs
echo oLink.TargetPath = "%CD%\distribution\LuyenGoPhim\LuyenGoPhim.exe" >> CreateShortcut.vbs
echo oLink.WorkingDirectory = "%CD%\distribution\LuyenGoPhim" >> CreateShortcut.vbs
echo oLink.Save >> CreateShortcut.vbs
cscript CreateShortcut.vbs
del CreateShortcut.vbs

echo Distribution package created successfully!
echo The package is available in the 'distribution' folder.
pause