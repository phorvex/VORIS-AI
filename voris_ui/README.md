# VORIS Flutter UI

Cross-platform user interface for VORIS (Versatile Offline Responsive Intelligence System).

## Supported Platforms

- ✅ Android
- ✅ iOS
- ✅ Windows
- ✅ Linux
- ✅ macOS (coming soon)
- ✅ Web (coming soon)

## Features

- 🎯 **Dashboard**: Real-time system statistics and quick actions
- 🎤 **Voice Assistant**: Natural language interaction with VORIS
- 🎬 **Media Player**: Full audio/video playback controls
- 📊 **System Monitor**: CPU, memory, disk, and network monitoring
- ⚙️ **Settings**: Customizable app configuration

## Prerequisites

- Flutter SDK 3.0+
- VORIS backend server running
- Platform-specific requirements:
  - **Android**: Android Studio, Android SDK
  - **iOS**: Xcode, CocoaPods
  - **Windows**: Visual Studio 2022
  - **Linux**: GTK+ development libraries

## Quick Start

### 1. Install Flutter

```bash
# Follow official Flutter installation guide:
# https://docs.flutter.dev/get-started/install
```

### 2. Get Dependencies

```bash
cd voris_ui
flutter pub get
```

### 3. Run on Your Platform

#### Android
```bash
flutter run -d android
```

#### iOS
```bash
flutter run -d ios
```

#### Windows
```bash
flutter run -d windows
```

#### Linux
```bash
flutter run -d linux
```

### 4. Configure VORIS Server

1. Open the app
2. Go to Settings
3. Set the Server URL (default: `http://localhost:8080`)
4. Ensure VORIS backend is running

## Building for Production

### Android APK
```bash
flutter build apk --release
# Output: build/app/outputs/flutter-apk/app-release.apk
```

### Android App Bundle (for Play Store)
```bash
flutter build appbundle --release
# Output: build/app/outputs/bundle/release/app-release.aab
```

### iOS
```bash
flutter build ios --release
# Then open in Xcode to archive and distribute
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

## Project Structure

```
voris_ui/
├── lib/
│   ├── main.dart                 # App entry point
│   ├── screens/                  # UI screens
│   │   ├── home_screen.dart      # Dashboard
│   │   ├── voice_screen.dart     # Voice assistant
│   │   ├── media_screen.dart     # Media player
│   │   ├── system_screen.dart    # System monitor
│   │   └── settings_screen.dart  # Settings
│   ├── services/                 # Business logic
│   │   ├── voris_api_service.dart # API client
│   │   └── settings_service.dart  # App settings
│   ├── widgets/                  # Reusable components
│   └── models/                   # Data models
├── android/                      # Android config
├── ios/                          # iOS config
├── windows/                      # Windows config
├── linux/                        # Linux config
└── assets/                       # Images, fonts, etc.
```

## Configuration

### Connecting to VORIS Server

The app needs to connect to a running VORIS backend server. By default, it tries to connect to `http://localhost:8080`.

For different scenarios:

1. **Same Device**: Use `http://localhost:8080` (default)
2. **Local Network**: Use your computer's local IP, e.g., `http://192.168.1.100:8080`
3. **Remote Server**: Use the public IP or domain

### Permissions

The app requires these permissions:

- **Android**: Internet, microphone, storage (configured in `android/app/src/main/AndroidManifest.xml`)
- **iOS**: Microphone, photo library (configured in `ios/Runner/Info.plist`)

## Development

### Hot Reload

While running, press:
- `r` to hot reload
- `R` to hot restart
- `q` to quit

### Debug Mode

```bash
flutter run --debug
```

### Analyze Code

```bash
flutter analyze
```

### Format Code

```bash
flutter format .
```

## Troubleshooting

### Cannot Connect to Server

1. Ensure VORIS backend is running
2. Check the server URL in Settings
3. For mobile devices, use your computer's local IP, not localhost
4. Check firewall settings

### Build Errors

```bash
# Clean build cache
flutter clean
flutter pub get
flutter pub upgrade
```

### Platform-Specific Issues

#### Android
- Ensure Android SDK is properly installed
- Check `android/local.properties` has correct SDK path

#### iOS
- Run `pod install` in `ios/` directory
- Ensure Xcode is updated

#### Windows
- Ensure Visual Studio 2022 with C++ tools is installed

#### Linux
- Install required packages:
  ```bash
  sudo apt-get install clang cmake ninja-build pkg-config libgtk-3-dev
  ```

## API Endpoints Used

The app communicates with these VORIS API endpoints:

- `GET /health` - Health check
- `GET /stats` - System statistics
- `POST /command` - Send text commands
- `POST /media/play` - Play media
- `POST /media/pause` - Pause playback
- `POST /media/stop` - Stop playback
- `POST /media/seek` - Seek position
- `POST /media/volume` - Set volume

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test on multiple platforms
5. Submit a pull request

## License

Same license as VORIS project.

## Support

For issues and questions:
- Check the main VORIS documentation
- Open an issue on GitHub
- Contact the development team
