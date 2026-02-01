# iOS-specific configuration

## Requirements

- Xcode 14.0 or later
- CocoaPods
- iOS 12.0 or later

## Setup

1. Install dependencies:
```bash
cd ios
pod install
cd ..
```

2. Open in Xcode:
```bash
open ios/Runner.xcworkspace
```

## Permissions

Configure in `Info.plist`:

- `NSMicrophoneUsageDescription` - For voice commands
- `NSPhotoLibraryUsageDescription` - For media access
- `NSCameraUsageDescription` - For camera features

## Building

### Debug Build
```bash
flutter build ios --debug
```

### Release Build
```bash
flutter build ios --release
```

### Archive for App Store
1. Open in Xcode
2. Select "Any iOS Device (arm64)"
3. Product > Archive
4. Follow distribution wizard

## Code Signing

Configure in Xcode:
- Select target "Runner"
- Go to "Signing & Capabilities"
- Select your team
- Xcode will handle provisioning

## Testing

### Simulator
```bash
flutter run -d "iPhone 14 Pro"
```

### Physical Device
```bash
flutter run -d <device-id>
```

## Troubleshooting

### Pod Install Issues
```bash
cd ios
pod deintegrate
pod install
cd ..
```

### Code Signing Issues
- Check Apple Developer account
- Ensure certificates are valid
- Update provisioning profiles
