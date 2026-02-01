# VORIS UI Setup Guide

Complete guide to set up and run VORIS UI on all platforms.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Platform-Specific Setup](#platform-specific-setup)
4. [Building & Running](#building--running)
5. [Connecting to VORIS](#connecting-to-voris)
6. [Deployment](#deployment)

---

## Prerequisites

### Required for All Platforms

1. **Flutter SDK 3.0+**
   ```bash
   # Install Flutter: https://docs.flutter.dev/get-started/install
   
   # Verify installation
   flutter doctor
   ```

2. **VORIS Backend**
   - VORIS server must be running
   - Default: `http://localhost:8080`
   - See main VORIS README for setup

### Platform-Specific Requirements

#### Android
- Android Studio
- Android SDK (API 21+)
- Java Development Kit (JDK) 11+

#### iOS
- macOS (required)
- Xcode 14.0+
- CocoaPods
- Active Apple Developer account (for device testing)

#### Windows
- Windows 10/11 (64-bit)
- Visual Studio 2022 with:
  - Desktop development with C++
  - Windows 10 SDK

#### Linux
- GTK+ 3.0 development libraries
- Clang, CMake, Ninja build
  ```bash
  sudo apt-get install clang cmake ninja-build pkg-config libgtk-3-dev
  ```

---

## Installation

### 1. Clone or Navigate to VORIS UI Directory

```bash
cd VORIS/voris_ui
```

### 2. Install Dependencies

```bash
flutter pub get
```

### 3. Verify Setup

```bash
flutter doctor
```

This will show what needs to be configured for each platform.

---

## Platform-Specific Setup

### Android Setup

1. **Install Android Studio**
   - Download from: https://developer.android.com/studio

2. **Configure SDK**
   ```bash
   flutter config --android-sdk <path-to-android-sdk>
   ```

3. **Accept Licenses**
   ```bash
   flutter doctor --android-licenses
   ```

4. **Enable USB Debugging** (for device testing)
   - Settings > About Phone > Tap Build Number 7 times
   - Settings > Developer Options > Enable USB Debugging

### iOS Setup

1. **Install Xcode** from App Store

2. **Install CocoaPods**
   ```bash
   sudo gem install cocoapods
   ```

3. **Setup iOS Dependencies**
   ```bash
   cd ios
   pod install
   cd ..
   ```

4. **Configure Signing**
   - Open `ios/Runner.xcworkspace` in Xcode
   - Select target "Runner"
   - Signing & Capabilities > Select your Team

### Windows Setup

1. **Install Visual Studio 2022**
   - Download Community edition
   - Select "Desktop development with C++"
   - Include Windows 10 SDK

2. **Enable Windows Desktop**
   ```bash
   flutter config --enable-windows-desktop
   ```

### Linux Setup

1. **Install Dependencies**
   
   **Ubuntu/Debian:**
   ```bash
   sudo apt-get update
   sudo apt-get install clang cmake ninja-build pkg-config libgtk-3-dev liblzma-dev
   ```
   
   **Fedora:**
   ```bash
   sudo dnf install clang cmake ninja-build pkg-config gtk3-devel
   ```
   
   **Arch:**
   ```bash
   sudo pacman -S clang cmake ninja pkg-config gtk3
   ```

2. **Enable Linux Desktop**
   ```bash
   flutter config --enable-linux-desktop
   ```

---

## Building & Running

### Development Mode

#### Android
```bash
# List available devices
flutter devices

# Run on connected device/emulator
flutter run -d android

# Or specify device ID
flutter run -d <device-id>
```

#### iOS
```bash
# Run on simulator
flutter run -d "iPhone 14 Pro"

# Run on device
flutter run -d <device-id>
```

#### Windows
```bash
flutter run -d windows
```

#### Linux
```bash
flutter run -d linux
```

### Production Builds

#### Android APK
```bash
# Standard APK
flutter build apk --release

# Split APKs (smaller size)
flutter build apk --split-per-abi --release

# Output: build/app/outputs/flutter-apk/
```

#### Android App Bundle (Play Store)
```bash
flutter build appbundle --release

# Output: build/app/outputs/bundle/release/app-release.aab
```

#### iOS
```bash
# Build
flutter build ios --release

# Then archive in Xcode:
open ios/Runner.xcworkspace
# Product > Archive > Distribute App
```

#### Windows
```bash
flutter build windows --release

# Output: build/windows/runner/Release/
# Distribute the entire Release folder
```

#### Linux
```bash
flutter build linux --release

# Output: build/linux/x64/release/bundle/
# Distribute the entire bundle folder
```

---

## Connecting to VORIS

### Same Device (Default)

URL: `http://localhost:8080`

1. Start VORIS backend:
   ```bash
   cd VORIS
   ./start_voris.sh
   ```

2. Run VORIS UI (use localhost)

### Different Device on Same Network

1. **Find your computer's IP:**
   
   **Linux/Mac:**
   ```bash
   ifconfig | grep "inet "
   # or
   ip addr show
   ```
   
   **Windows:**
   ```bash
   ipconfig
   ```

2. **Use IP in VORIS UI:**
   - Example: `http://192.168.1.100:8080`
   - Go to Settings > Connection > Server URL

3. **Ensure VORIS is accessible:**
   ```bash
   # Start VORIS with 0.0.0.0 to allow external connections
   # Check config/config.yaml:
   api_server:
     host: "0.0.0.0"
     port: 8080
   ```

4. **Check Firewall:**
   
   **Linux:**
   ```bash
   sudo ufw allow 8080
   ```
   
   **Windows:**
   - Windows Defender Firewall > Allow an app
   - Add Python/VORIS

### Remote Server

If hosting VORIS on a cloud server:
- Use public IP or domain: `http://your-server.com:8080`
- Ensure port 8080 is open
- Consider using HTTPS for security

---

## Deployment

### Android - Google Play Store

1. **Create Keystore**
   ```bash
   keytool -genkey -v -keystore ~/voris-key.jks -keyalg RSA -keysize 2048 -validity 10000 -alias voris
   ```

2. **Configure Signing**
   
   Create `android/key.properties`:
   ```properties
   storePassword=your-password
   keyPassword=your-password
   keyAlias=voris
   storeFile=/path/to/voris-key.jks
   ```

3. **Build App Bundle**
   ```bash
   flutter build appbundle --release
   ```

4. **Upload to Play Console**
   - Create app listing
   - Upload AAB file
   - Submit for review

### iOS - App Store

1. **Archive in Xcode**
   ```bash
   open ios/Runner.xcworkspace
   ```
   - Product > Archive
   - Window > Organizer

2. **Distribute**
   - Validate App
   - Distribute App
   - Choose App Store Connect
   - Upload

3. **Submit in App Store Connect**
   - Add app information
   - Screenshots
   - Submit for review

### Windows - Microsoft Store

1. **Create MSIX Package**
   ```bash
   flutter pub run msix:create
   ```

2. **Submit to Partner Center**
   - Create app listing
   - Upload MSIX
   - Submit for certification

### Linux - Distribution

#### .deb Package (Debian/Ubuntu)
```bash
# See linux/README.md for detailed instructions
./create_deb_package.sh
```

#### AppImage
```bash
./create_appimage.sh
```

#### Snap Package
```bash
snapcraft
```

#### Flatpak
```bash
flatpak-builder --force-clean build-dir org.voris.ui.yml
```

---

## Troubleshooting

### Cannot Connect to VORIS

**Check:**
1. ✅ VORIS backend is running
2. ✅ Correct server URL in Settings
3. ✅ On mobile: use computer's IP, not localhost
4. ✅ Firewall allows port 8080
5. ✅ Both devices on same network

**Test connection:**
```bash
# From mobile device, test with browser:
http://YOUR_COMPUTER_IP:8080/health

# Should return: {"status":"healthy","version":"1.0.0"}
```

### Build Errors

```bash
# Clean and rebuild
flutter clean
flutter pub get
flutter pub upgrade
flutter build <platform>
```

### Hot Reload Not Working

```bash
# Restart app
flutter run
# Then press 'R' for hot restart
```

### Dependencies Not Installing

```bash
# Update Flutter
flutter upgrade

# Clear pub cache
flutter pub cache repair

# Reinstall
rm -rf pubspec.lock
flutter pub get
```

### Platform-Specific Issues

**Android:**
- Update Android SDK: Android Studio > SDK Manager
- Check `android/local.properties` has correct paths

**iOS:**
- Update CocoaPods: `sudo gem install cocoapods`
- Reinstall pods: `cd ios && pod install`
- Clean Xcode: Product > Clean Build Folder

**Windows:**
- Update Visual Studio
- Ensure Windows SDK is installed

**Linux:**
- Install missing libraries (check with `flutter doctor`)
- Update GTK: `sudo apt-get update && sudo apt-get upgrade`

---

## Quick Reference

### Essential Commands

```bash
# Check setup
flutter doctor

# Get dependencies
flutter pub get

# Run debug
flutter run -d <platform>

# Build release
flutter build <platform> --release

# Analyze code
flutter analyze

# Format code
flutter format .

# Update dependencies
flutter pub upgrade

# Clean build
flutter clean
```

### Testing

```bash
# Run all tests
flutter test

# Run specific test
flutter test test/widget_test.dart

# Integration tests
flutter drive --target=test_driver/app.dart
```

---

## Support

- **Documentation**: See README.md files in each directory
- **Issues**: Open GitHub issue
- **VORIS Docs**: Check main VORIS documentation

## Next Steps

1. ✅ Complete platform setup
2. ✅ Build and run app
3. ✅ Connect to VORIS backend
4. ✅ Explore features
5. ✅ Customize as needed
6. ✅ Deploy to stores

Happy building! 🚀
