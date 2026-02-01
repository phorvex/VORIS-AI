# Windows-specific configuration

## Requirements

- Windows 10 or later (64-bit)
- Visual Studio 2022 with:
  - Desktop development with C++
  - Windows 10 SDK

## Setup

```bash
# Enable Windows desktop support
flutter config --enable-windows-desktop
```

## Building

### Debug Build
```bash
flutter build windows --debug
```

### Release Build
```bash
flutter build windows --release
```

Output location: `build/windows/runner/Release/`

## Distribution

The release build contains:
- `voris_ui.exe` - Main executable
- `flutter_windows.dll` - Flutter engine
- `data/` - App resources

Package these together for distribution.

## Creating Installer

Use tools like:
- Inno Setup
- WiX Toolset
- Advanced Installer

Example Inno Setup script:
```iss
[Setup]
AppName=VORIS UI
AppVersion=1.0.0
DefaultDirName={pf}\VORIS
OutputDir=installer
OutputBaseFilename=voris_ui_setup

[Files]
Source: "build\windows\runner\Release\*"; DestDir: "{app}"; Flags: recursesubdirs
```

## Running

### From Flutter
```bash
flutter run -d windows
```

### Standalone
Navigate to build folder and run `voris_ui.exe`

## Debugging

Use Visual Studio for native debugging:
1. Open `windows/runner.sln`
2. Set breakpoints
3. Run with F5

## Permissions

Windows apps don't require explicit permissions for:
- Network access
- File system access (user folders)

Firewall may prompt on first network use.
