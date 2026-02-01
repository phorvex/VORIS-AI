# VORIS UI - Complete Documentation

## 📚 Table of Contents

1. [Introduction](#introduction)
2. [Architecture](#architecture)
3. [Getting Started](#getting-started)
4. [Features Documentation](#features-documentation)
5. [Development Guide](#development-guide)
6. [Deployment](#deployment)

---

## Introduction

VORIS UI is the official cross-platform user interface for VORIS (Versatile Offline Responsive Intelligence System). Built with Flutter, it provides a native experience on Android, iOS, Windows, and Linux.

### Technology Stack

- **Framework**: Flutter 3.0+
- **Language**: Dart
- **State Management**: Provider
- **HTTP Client**: Dio & HTTP
- **UI Design**: Material Design 3
- **Charts**: FL Chart

### Key Features

✅ **Cross-Platform**: Single codebase for all platforms  
✅ **Real-Time Updates**: Live system monitoring  
✅ **Voice Interface**: Natural language interaction  
✅ **Media Control**: Full audio/video playback  
✅ **System Monitoring**: CPU, memory, disk, network  
✅ **Beautiful UI**: Modern Material Design  
✅ **Offline Capable**: Works without constant connection  

---

## Architecture

### Project Structure

```
voris_ui/
├── lib/
│   ├── main.dart                      # App entry point
│   ├── screens/                       # UI Screens
│   │   ├── home_screen.dart           # Dashboard
│   │   ├── voice_screen.dart          # Voice assistant
│   │   ├── media_screen.dart          # Media player
│   │   ├── system_screen.dart         # System monitor
│   │   └── settings_screen.dart       # Settings
│   ├── services/                      # Business Logic
│   │   ├── voris_api_service.dart     # API communication
│   │   └── settings_service.dart      # App settings
│   ├── widgets/                       # Reusable widgets
│   └── models/                        # Data models
├── assets/                            # Images, fonts
├── android/                           # Android config
├── ios/                               # iOS config
├── windows/                           # Windows config
├── linux/                             # Linux config
└── test/                              # Unit tests
```

### Architecture Pattern

**MVVM (Model-View-ViewModel)**
- **Models**: Data structures (in `models/`)
- **Views**: UI screens (in `screens/`)
- **ViewModels**: Business logic (in `services/`)

**State Management**: Provider pattern
- Reactive UI updates
- Centralized state
- Easy to test

### API Communication

The app communicates with VORIS backend via REST API:

```dart
VorisApiService
  ├── checkHealth()      // Health check
  ├── getStats()         // System statistics
  ├── sendCommand()      // Text commands
  └── Media controls
      ├── playMedia()
      ├── pauseMedia()
      ├── stopMedia()
      ├── seekMedia()
      └── setVolume()
```

### Data Flow

```
User Input → Screen → Service → API → VORIS Backend
                ↓                        ↓
            Provider           Response/Update
                ↓                        ↓
          UI Update ← Notify Listeners ←┘
```

---

## Getting Started

### Prerequisites

**Essential:**
- Flutter SDK 3.0+
- Dart SDK 3.0+
- VORIS backend running

**Platform-Specific:**
- **Android**: Android Studio, SDK 21+
- **iOS**: Xcode 14+, macOS, CocoaPods
- **Windows**: Visual Studio 2022, Windows SDK
- **Linux**: GTK 3.0, Clang, CMake, Ninja

### Quick Setup

```bash
cd voris_ui

# Install dependencies
flutter pub get

# Run on your platform
flutter run -d <platform>
```

For detailed setup, see [SETUP_GUIDE.md](SETUP_GUIDE.md)

---

## Features Documentation

### 1. Dashboard (HomeScreen)

**Purpose**: Main landing page with system overview

**Components**:
- Welcome card with gradient
- System statistics grid (4 cards)
- Connection status indicator
- Quick action chips

**Key Functions**:
```dart
_buildWelcomeCard()      // Gradient welcome banner
_buildSystemStatsGrid()   // Stats cards
_buildQuickActions()      // Action chips
```

**Data Source**: `VorisApiService.systemStats`

**Refresh**: Pull-to-refresh gesture

### 2. Voice Assistant (VoiceScreen)

**Purpose**: Natural language interaction with VORIS

**Components**:
- Conversation history list
- Voice visualizer (animated bars)
- Text input field
- Microphone button

**Features**:
- Real-time voice visualization
- Conversation bubbles (user vs VORIS)
- Text alternative for voice
- Send button for text commands

**Key Functions**:
```dart
_toggleListening()    // Start/stop voice
_sendCommand()        // Process command
_buildVoiceVisualizer() // Animated bars
```

### 3. Media Player (MediaScreen)

**Purpose**: Control audio/video playback

**Components**:
- Media card with gradient
- Playback controls (prev, play/pause, next)
- Progress slider
- Volume control
- Source input field
- Quick access chips

**Supported Formats**:
- Audio: MP3, WAV, FLAC, AAC, OGG, M4A
- Video: MP4, AVI, MKV, MOV, WebM

**Key Functions**:
```dart
_togglePlayback()  // Play/pause
_playSource()      // Start playback
```

**API Endpoints Used**:
- `/media/play`
- `/media/pause`
- `/media/stop`
- `/media/seek`
- `/media/volume`

### 4. System Monitor (SystemScreen)

**Purpose**: Real-time system performance monitoring

**Components**:
- System health card
- Performance metrics list
- Module status indicators
- System action buttons

**Metrics Displayed**:
- CPU usage (%)
- Memory usage (%)
- Disk usage (%)
- Network status
- Module states

**Key Functions**:
```dart
_buildSystemHealthCard()    // Health indicator
_buildPerformanceMetrics()  // Metrics list
_buildModuleStatus()        // Module states
_runDiagnostics()          // Trigger diagnostics
```

**Auto-Refresh**: Polls every 5 seconds

### 5. Settings (SettingsScreen)

**Purpose**: App configuration

**Sections**:
1. **Connection**: Server URL, status
2. **Appearance**: Dark/light mode
3. **Features**: Voice, notifications
4. **About**: Version, help

**Persistent Storage**: SharedPreferences

**Key Functions**:
```dart
setServerUrl()      // Update server
setDarkMode()       // Toggle theme
setVoiceEnabled()   // Toggle voice
```

---

## Development Guide

### Adding a New Screen

1. **Create screen file**:
```dart
// lib/screens/my_screen.dart
import 'package:flutter/material.dart';

class MyScreen extends StatelessWidget {
  const MyScreen({super.key});
  
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('My Screen')),
      body: Center(child: Text('Content here')),
    );
  }
}
```

2. **Add to navigation** in `home_screen.dart`:
```dart
final List<Widget> _screens = [
  // ... existing screens
  const MyScreen(),
];

// Add NavigationDestination
```

### Adding API Endpoint

1. **Add method to VorisApiService**:
```dart
Future<Map<String, dynamic>?> myNewEndpoint() async {
  try {
    final response = await http.get(
      Uri.parse('$baseUrl/my/endpoint'),
    ).timeout(const Duration(seconds: 5));
    
    if (response.statusCode == 200) {
      return json.decode(response.body);
    }
  } catch (e) {
    debugPrint('Error: $e');
  }
  return null;
}
```

2. **Use in screen**:
```dart
final api = Provider.of<VorisApiService>(context);
final result = await api.myNewEndpoint();
```

### Adding a Setting

1. **Add to SettingsService**:
```dart
bool _mySetting = false;
bool get mySetting => _mySetting;

Future<void> setMySetting(bool value) async {
  _mySetting = value;
  final prefs = await SharedPreferences.getInstance();
  await prefs.setBool('my_setting', value);
  notifyListeners();
}
```

2. **Add to UI** in `settings_screen.dart`:
```dart
SwitchListTile(
  title: const Text('My Setting'),
  value: settings.mySetting,
  onChanged: (value) => settings.setMySetting(value),
)
```

### Testing

#### Unit Tests
```bash
flutter test
```

#### Widget Tests
```dart
testWidgets('My widget test', (WidgetTester tester) async {
  await tester.pumpWidget(MyApp());
  expect(find.text('VORIS'), findsOneWidget);
});
```

#### Integration Tests
```bash
flutter drive --target=test_driver/app.dart
```

### Code Quality

```bash
# Analyze code
flutter analyze

# Format code
flutter format .

# Check for issues
dart analyze
```

### Performance

**Tips**:
- Use `const` constructors
- Avoid rebuilding entire widget tree
- Use `ListView.builder` for long lists
- Implement pagination for large data

**Profiling**:
```bash
flutter run --profile
# Press 'p' to show performance overlay
```

---

## Deployment

### Version Management

Update version in `pubspec.yaml`:
```yaml
version: 1.0.0+1  # version+build_number
```

### Platform-Specific Build Instructions

#### Android

**Debug**:
```bash
flutter build apk --debug
```

**Release**:
```bash
flutter build apk --release
```

**App Bundle**:
```bash
flutter build appbundle --release
```

**Signing**: Configure in `android/key.properties`

#### iOS

**Build**:
```bash
flutter build ios --release
```

**Archive**: Use Xcode for App Store submission

#### Windows

```bash
flutter build windows --release
```

Output: `build/windows/runner/Release/`

#### Linux

```bash
flutter build linux --release
```

Output: `build/linux/x64/release/bundle/`

### CI/CD

**GitHub Actions example**:
```yaml
name: Build and Test

on: [push, pull_request]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: subosito/flutter-action@v2
      - run: flutter pub get
      - run: flutter test
      - run: flutter build apk
```

---

## API Reference

### Endpoints Used

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check |
| `/stats` | GET | System statistics |
| `/command` | POST | Send text command |
| `/media/play` | POST | Play media |
| `/media/pause` | POST | Pause playback |
| `/media/stop` | POST | Stop playback |
| `/media/seek` | POST | Seek position |
| `/media/volume` | POST | Set volume |

### Request/Response Examples

**Health Check**:
```bash
GET /health
Response: {"status": "healthy", "version": "1.0.0"}
```

**Send Command**:
```bash
POST /command
Body: {"text": "what time is it"}
Response: {"success": true, "result": "It is 3:45 PM"}
```

**Play Media**:
```bash
POST /media/play
Body: {"source": "/path/to/file.mp3"}
Response: {"status": "playing"}
```

---

## Contributing

### Guidelines

1. Follow Flutter style guide
2. Write tests for new features
3. Update documentation
4. Use meaningful commit messages
5. Test on multiple platforms

### Pull Request Process

1. Fork the repository
2. Create feature branch
3. Make changes
4. Run tests and linting
5. Submit PR with description

---

## License

Same as main VORIS project.

---

## Support

- **Documentation**: This file and others in `voris_ui/`
- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions

---

**Built with ❤️ using Flutter**
