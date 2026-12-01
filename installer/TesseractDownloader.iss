; Instalador do Tesseract Downloader — compile com Inno Setup 6 (ou rode: python build.py)

#define AppName "Tesseract Downloader"
#ifndef AppVersion
  #define AppVersion "2.0.0"
#endif
#define AppPublisher "Tesseract Studio / Emerson de Souza Gonçalves"
#define AppURL "https://github.com/emersonsg01/Max-Downloader"
#define AppExe "Tesseract Downloader.exe"

[Setup]
AppId={{8F3C2B1A-6D4E-4C9B-9E2F-7A1D5B3C8E40}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL=https://portifolio-henna-omega.vercel.app/
AppSupportURL={#AppURL}/issues
AppUpdatesURL={#AppURL}/releases
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
; novo nome a partir da 2.0: não reaproveita a pasta antiga "Max Downloader"
UsePreviousAppDir=no
UsePreviousGroup=no
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
OutputDir=..\dist\installer
OutputBaseFilename=TesseractDownloader-Setup-{#AppVersion}
SetupIconFile=..\assets\icon.ico
UninstallDisplayIcon={app}\{#AppExe}
UninstallDisplayName={#AppName}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0

[Languages]
Name: "ptbr"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "..\dist\Tesseract Downloader\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[InstallDelete]
; limpa a instalação e os atalhos do antigo "Max Downloader" (mesmo AppId, versões 1.x)
Type: filesandordirs; Name: "{autopf}\Max Downloader"
Type: files; Name: "{autoprograms}\Max Downloader.lnk"
Type: files; Name: "{autodesktop}\Max Downloader.lnk"

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppName}}"; Flags: nowait postinstall skipifsilent
