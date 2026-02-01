# Linux-specific configuration

## Requirements

- GTK+ 3.0 development libraries
- pkg-config
- Clang
- CMake
- Ninja build

## Setup

### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install clang cmake ninja-build pkg-config libgtk-3-dev \
  liblzma-dev libstdc++-12-dev
```

### Fedora
```bash
sudo dnf install clang cmake ninja-build pkg-config gtk3-devel
```

### Arch Linux
```bash
sudo pacman -S clang cmake ninja pkg-config gtk3
```

Enable Linux desktop support:
```bash
flutter config --enable-linux-desktop
```

## Building

### Debug Build
```bash
flutter build linux --debug
```

### Release Build
```bash
flutter build linux --release
```

Output location: `build/linux/x64/release/bundle/`

## Distribution

The release bundle contains:
- `voris_ui` - Main executable
- `lib/` - Required libraries
- `data/` - App resources

### Creating .deb Package

```bash
# Install dpkg-deb
sudo apt-get install dpkg-deb

# Create package structure
mkdir -p debian/DEBIAN debian/usr/local/bin debian/usr/share/applications

# Copy files
cp -r build/linux/x64/release/bundle/* debian/usr/local/bin/voris_ui/

# Create control file
cat > debian/DEBIAN/control << EOF
Package: voris-ui
Version: 1.0.0
Architecture: amd64
Maintainer: Your Name <email@example.com>
Description: VORIS User Interface
 Cross-platform UI for VORIS Intelligence System
EOF

# Build package
dpkg-deb --build debian voris-ui_1.0.0_amd64.deb
```

### Creating AppImage

Use `appimagetool`:
```bash
# Download appimagetool
wget https://github.com/AppImage/AppImageKit/releases/download/continuous/appimagetool-x86_64.AppImage
chmod +x appimagetool-x86_64.AppImage

# Create AppDir structure
mkdir -p AppDir/usr/bin AppDir/usr/lib

# Copy files
cp -r build/linux/x64/release/bundle/* AppDir/usr/bin/

# Create desktop file
cat > AppDir/voris-ui.desktop << EOF
[Desktop Entry]
Name=VORIS UI
Exec=voris_ui
Icon=voris
Type=Application
Categories=Utility;
EOF

# Build AppImage
./appimagetool-x86_64.AppImage AppDir voris-ui-x86_64.AppImage
```

## Running

### From Flutter
```bash
flutter run -d linux
```

### Standalone
```bash
cd build/linux/x64/release/bundle/
./voris_ui
```

## Desktop Integration

Create desktop entry at `~/.local/share/applications/voris-ui.desktop`:

```desktop
[Desktop Entry]
Version=1.0
Type=Application
Name=VORIS UI
Comment=VORIS Intelligence System Interface
Exec=/path/to/voris_ui
Icon=/path/to/icon.png
Categories=Utility;System;
Terminal=false
```

## Permissions

No special permissions required. App runs with user privileges.

## Troubleshooting

### Missing Libraries
```bash
# Check missing dependencies
ldd build/linux/x64/release/bundle/voris_ui

# Install missing libraries
sudo apt-get install <library-package>
```

### GTK Theme Issues
Set GTK theme:
```bash
export GTK_THEME=Adwaita:dark
./voris_ui
```
