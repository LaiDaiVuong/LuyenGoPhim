[Setup]
AppName=LuyenGoPhim
AppVersion=2.3
DefaultDirName={pf}\LuyenGoPhim
DefaultGroupName=LuyenGoPhim
OutputDir=distribution
OutputBaseFilename=setup_LuyenGoPhim
Compression=lzma
SolidCompression=yes

[Files]
Source: "dist\LuyenGoPhim.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "data\*"; DestDir: "{app}\data"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "sounds\*"; DestDir: "{app}\sounds"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\LuyenGoPhim"; Filename: "{app}\LuyenGoPhim.exe"

[Run]
Filename: "{app}\LuyenGoPhim.exe"; Description: "Launch LuyenGoPhim"; Flags: nowait postinstall skipifsilent
