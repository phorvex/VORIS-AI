# Android-specific configuration

## Permissions

The following permissions are required and configured in `AndroidManifest.xml`:

- `INTERNET` - For connecting to VORIS server
- `RECORD_AUDIO` - For voice commands
- `READ_EXTERNAL_STORAGE` - For media file access
- `WRITE_EXTERNAL_STORAGE` - For saving files

## Minimum SDK

- Minimum SDK: 21 (Android 5.0)
- Target SDK: 33 (Android 13)

## Building

### Debug Build
```bash
flutter build apk --debug
```

### Release Build
```bash
flutter build apk --release
```

### Split APKs (smaller size)
```bash
flutter build apk --split-per-abi
```

## Signing

For release builds, configure signing in `android/key.properties`:

```properties
storePassword=<password>
keyPassword=<password>
keyAlias=upload
storeFile=<path-to-keystore>
```

## Testing on Device

```bash
# List devices
flutter devices

# Run on specific device
flutter run -d <device-id>
```

## Network Security

For connecting to local servers during development, network security config is set to allow clear text traffic.
