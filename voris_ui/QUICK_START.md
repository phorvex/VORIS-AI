# 🚀 VORIS UI - Quick Start Card

## 📦 Installation

```bash
cd VORIS/voris_ui
flutter pub get
```

## ▶️ Run Commands

| Platform | Command |
|----------|---------|
| 🤖 Android | `flutter run -d android` |
| 🍎 iOS | `flutter run -d ios` |
| 🪟 Windows | `flutter run -d windows` |
| 🐧 Linux | `flutter run -d linux` |

## 🔧 First-Time Setup

1. Start VORIS backend: `cd .. && ./start_voris.sh`
2. Launch VORIS UI (use command above)
3. Open Settings ⚙️
4. Set Server URL:
   - Same device: `http://localhost:8080`
   - Network: `http://YOUR_IP:8080`
5. Done! ✅

## 📱 Features

| Tab | Icon | Purpose |
|-----|------|---------|
| Dashboard | 📊 | System overview & stats |
| Voice | 🎤 | Talk to VORIS |
| Media | ▶️ | Play audio/video |
| System | 💻 | Monitor performance |
| Settings | ⚙️ | Configure app |

## 🏗️ Build for Production

```bash
# Android
flutter build apk --release

# iOS  
flutter build ios --release

# Windows
flutter build windows --release

# Linux
flutter build linux --release
```

## 🆘 Quick Fixes

**Can't connect?**
```bash
# Check VORIS is running
curl http://localhost:8080/health

# Should return: {"status":"healthy","version":"1.0.0"}
```

**Build errors?**
```bash
flutter clean
flutter pub get
flutter build <platform>
```

**Missing dependencies?**
```bash
flutter doctor          # Check what's missing
flutter pub upgrade     # Update packages
```

## 📚 Documentation

- `README.md` - Overview
- `SETUP_GUIDE.md` - Detailed setup
- `USER_GUIDE.md` - How to use
- `DOCUMENTATION.md` - Technical docs

## 🎨 Customization

**Toggle Dark Mode**: Settings → Appearance → Dark Mode

**Change Server**: Settings → Connection → Server URL

## 🔑 Keyboard Shortcuts (Desktop)

- `Ctrl+R` - Refresh
- `Ctrl+V` - Voice tab
- `Ctrl+M` - Media tab
- `Ctrl+S` - Settings
- `Ctrl+Q` - Quit

## 🌐 Connection Examples

```bash
# Local (same device)
http://localhost:8080

# Local network (find your IP with ifconfig or ipconfig)
http://192.168.1.100:8080

# Remote server
http://voris.example.com:8080
```

## 💡 Pro Tips

✅ Use dark mode to save battery  
✅ Pull down on Dashboard to refresh  
✅ Type OR speak commands in Voice tab  
✅ System monitor auto-updates every 5 seconds  
✅ All settings saved automatically  

## 📞 Support

Issues? → GitHub Issues  
Questions? → GitHub Discussions  
Docs? → `/voris_ui/` directory

---

**Version 1.0.0** | Built with Flutter ❤️
