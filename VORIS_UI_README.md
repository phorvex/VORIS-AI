# VORIS UI - Cross-Platform Interface

**Status**: ✅ Fully Implemented  
**Version**: 1.0.0  
**Platforms**: Android, iOS, Windows, Linux

---

## Overview

A beautiful, modern cross-platform user interface for VORIS built with Flutter. Provides native apps for mobile and desktop platforms with a consistent, intuitive experience across all devices.

## Features

### 🎯 Dashboard
- Real-time system statistics
- Connection status monitoring
- Quick action shortcuts
- System health overview

### 🎤 Voice Assistant
- Natural language commands
- Voice visualization
- Conversation history
- Text and voice input

### 🎬 Media Player
- Full playback controls
- Volume adjustment
- Progress seeking
- Multiple format support

### 📊 System Monitor
- CPU, Memory, Disk, Network metrics
- Module status indicators
- System health alerts
- Diagnostic tools

### ⚙️ Settings
- Server configuration
- Dark/Light mode
- Feature toggles
- Help & support

## Platforms

| Platform | Status | Build Command |
|----------|--------|---------------|
| Android  | ✅ Ready | `flutter build apk` |
| iOS      | ✅ Ready | `flutter build ios` |
| Windows  | ✅ Ready | `flutter build windows` |
| Linux    | ✅ Ready | `flutter build linux` |

## Quick Start

### Prerequisites
- Flutter 3.0+
- VORIS backend running

### Setup & Run

```bash
cd voris_ui

# Install dependencies
flutter pub get

# Run on your platform
flutter run -d android   # Android
flutter run -d ios       # iOS
flutter run -d windows   # Windows
flutter run -d linux     # Linux
```

### First Use
1. Open app
2. Go to Settings
3. Set Server URL (default: `http://localhost:8080`)
4. Start using VORIS!

## Architecture

**Framework**: Flutter (Dart)  
**State Management**: Provider  
**Design**: Material Design 3  
**HTTP Client**: Dio & HTTP package  

**Structure**:
- `lib/screens/` - UI screens (Dashboard, Voice, Media, System, Settings)
- `lib/services/` - Business logic (API, Settings)
- `lib/widgets/` - Reusable components
- `lib/models/` - Data structures

## API Integration

Connects to VORIS backend REST API:
- `/health` - Connection status
- `/stats` - System statistics
- `/command` - Send commands
- `/media/*` - Media controls

## Documentation

- **[README.md](voris_ui/README.md)** - Quick overview
- **[SETUP_GUIDE.md](voris_ui/SETUP_GUIDE.md)** - Detailed setup for all platforms
- **[USER_GUIDE.md](voris_ui/USER_GUIDE.md)** - How to use the app
- **[DOCUMENTATION.md](voris_ui/DOCUMENTATION.md)** - Technical documentation
- **Platform Guides**:
  - [android/README.md](voris_ui/android/README.md)
  - [ios/README.md](voris_ui/ios/README.md)
  - [windows/README.md](voris_ui/windows/README.md)
  - [linux/README.md](voris_ui/linux/README.md)

## Building for Production

### Android (APK)
```bash
flutter build apk --release
# Output: build/app/outputs/flutter-apk/app-release.apk
```

### Android (App Bundle for Play Store)
```bash
flutter build appbundle --release
# Output: build/app/outputs/bundle/release/app-release.aab
```

### iOS (App Store)
```bash
flutter build ios --release
# Then archive in Xcode
```

### Windows
```bash
flutter build windows --release
# Output: build/windows/runner/Release/
```

### Linux
```bash
flutter build linux --release
# Output: build/linux/x64/release/bundle/
```

## Screenshots & UI

### Color Scheme
- **Primary**: Cyan (#00BCD4) - VORIS brand color
- **Theme**: Material Design 3
- **Modes**: Light and Dark

### Layout
- **Bottom Navigation**: 5 tabs for main features
- **App Bar**: Shows title and connection status
- **Cards**: Modern elevated cards for content
- **Responsive**: Adapts to screen sizes

## Connection Setup

### Same Device
```
Server URL: http://localhost:8080
Use when: VORIS running on same computer
```

### Local Network
```
Server URL: http://192.168.1.X:8080
Use when: Mobile device connecting to computer
Find IP: ifconfig (Linux/Mac) or ipconfig (Windows)
```

### Remote Server
```
Server URL: http://your-server.com:8080
Use when: VORIS hosted on cloud server
```

## Requirements

### Development
- Flutter SDK 3.0+
- Dart SDK 3.0+
- Platform-specific tools (see SETUP_GUIDE.md)

### Runtime
- **Android**: Android 5.0+ (API 21+)
- **iOS**: iOS 12.0+
- **Windows**: Windows 10+ (64-bit)
- **Linux**: GTK 3.0+

## Project Statistics

- **Language**: Dart
- **Framework**: Flutter
- **Lines of Code**: ~2000+
- **Screens**: 5 main screens
- **Services**: 2 core services
- **Dependencies**: 20+ packages

## Key Dependencies

```yaml
# UI & Design
flutter: ^3.0.0
google_fonts: ^6.1.0
flutter_animate: ^4.3.0

# State Management
provider: ^6.1.1

# Networking
http: ^1.1.2
dio: ^5.4.0

# Storage
shared_preferences: ^2.2.2

# Media
audioplayers: ^5.2.1
video_player: ^2.8.1

# Charts
fl_chart: ^0.65.0
```

## Development Workflow

```bash
# Hot reload during development
flutter run
# Press 'r' for hot reload, 'R' for hot restart

# Analyze code
flutter analyze

# Format code
flutter format .

# Run tests
flutter test

# Build for release
flutter build <platform> --release
```

## Troubleshooting

### Cannot Connect
1. ✅ Ensure VORIS backend is running
2. ✅ Check server URL in Settings
3. ✅ Use computer's IP for mobile devices
4. ✅ Check firewall allows port 8080

### Build Errors
```bash
flutter clean
flutter pub get
flutter build <platform>
```

### Platform Issues
- **Android**: Update Android SDK
- **iOS**: Run `pod install` in ios/
- **Windows**: Install Visual Studio 2022 with C++
- **Linux**: Install GTK dependencies

## Security & Privacy

✅ **No data collection**  
✅ **No third-party analytics**  
✅ **All data stays on your VORIS server**  
✅ **Open source**  

## Future Enhancements

Potential additions:
- 📱 Tablet-optimized layouts
- 🌐 Web version
- 🎨 Custom themes
- 📷 Camera integration for perception
- 🔔 Push notifications
- 📊 Advanced charts
- 🎮 Widgets and shortcuts

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes with tests
4. Submit pull request
5. Test on multiple platforms

## License

Same as main VORIS project.

## Support

- **Documentation**: See docs in `voris_ui/`
- **Issues**: GitHub Issues
- **Questions**: GitHub Discussions

---

## Quick Command Reference

```bash
# Setup
cd voris_ui
flutter pub get
./setup.sh  # Automated setup

# Development
flutter run -d <platform>

# Production Builds
flutter build apk --release          # Android APK
flutter build appbundle --release    # Android Bundle
flutter build ios --release          # iOS
flutter build windows --release      # Windows
flutter build linux --release        # Linux

# Maintenance
flutter clean                        # Clean build
flutter pub upgrade                  # Update deps
flutter analyze                      # Check code
flutter format .                     # Format code
```

---

**The VORIS UI brings the power of VORIS to every device! 🚀**

For detailed instructions, see the comprehensive guides in the `voris_ui/` directory.
