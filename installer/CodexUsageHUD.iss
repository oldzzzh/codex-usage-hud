[Setup]
AppName=Codex Usage HUD
AppVersion=0.1.0
DefaultDirName={localappdata}\CodexUsageHUD
PrivilegesRequired=lowest
DisableProgramGroupPage=yes
OutputDir=..\dist
OutputBaseFilename=CodexUsageHUD-Setup

[Files]
Source: "..\dist\CodexUsageHUD\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Run]
Filename: "{app}\CodexUsageHUD.exe"; Description: "Launch Codex Usage HUD"; Flags: nowait postinstall skipifsilent
