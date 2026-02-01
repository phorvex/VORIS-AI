# VORIS UI - User Guide

Complete guide to using the VORIS user interface.

## Overview

VORIS UI is a modern, cross-platform interface for interacting with your VORIS Intelligence System. Available on Android, iOS, Windows, and Linux, it provides a beautiful and intuitive way to access all of VORIS's capabilities.

## Features

### 🏠 Dashboard
- **Real-time System Stats**: View commands processed, uptime, media plays, and calculations
- **Connection Status**: Always know if you're connected to VORIS
- **Quick Actions**: Fast access to common tasks
- **System Overview**: At-a-glance health monitoring

### 🎤 Voice Assistant
- **Natural Language**: Talk to VORIS like you would a person
- **Voice Visualization**: See when VORIS is listening
- **Conversation History**: Review past interactions
- **Text or Voice**: Type or speak your commands

### 🎬 Media Player
- **Full Playback Control**: Play, pause, stop, seek
- **Volume Control**: Adjust audio levels
- **Multiple Formats**: Support for all audio and video formats
- **Quick Access**: Browse your media libraries

### 📊 System Monitor
- **Performance Metrics**: CPU, memory, disk, and network usage
- **Module Status**: See which VORIS modules are active
- **Health Monitoring**: Real-time system health
- **Diagnostics**: Run system checks and view logs

### ⚙️ Settings
- **Server Configuration**: Connect to any VORIS instance
- **Appearance**: Light/dark mode toggle
- **Features**: Enable/disable voice and notifications
- **About**: App version and information

## Getting Started

### First Launch

1. **Open VORIS UI** on your device
2. **Check Connection**: Look for the status indicator in the top right
   - 🟢 Green = Connected
   - 🔴 Red = Disconnected

3. **Configure Server** (if needed):
   - Tap Settings (⚙️)
   - Tap "Server URL"
   - Enter your VORIS server address
   - Default: `http://localhost:8080`

4. **Start Using VORIS!**

### Connection Scenarios

#### Same Device
- URL: `http://localhost:8080`
- Use this if VORIS backend is on the same computer/device

#### Local Network
- URL: `http://192.168.1.X:8080` (your computer's IP)
- Use this for phones/tablets connecting to a computer on your network
- Find your IP:
  - **Linux/Mac**: Run `ifconfig` or `ip addr`
  - **Windows**: Run `ipconfig`

#### Remote Server
- URL: `http://your-server.com:8080`
- Use this if hosting VORIS on a cloud server

## Using the Dashboard

The Dashboard is your home base for VORIS.

### Status Overview
- **Commands**: Total commands processed
- **Uptime**: How long VORIS has been running
- **Media Plays**: Number of media files played
- **Calculations**: Computations performed

### Quick Actions
- **Voice Command**: Jump to voice interface
- **Calculator**: Quick calculation dialog
- **System Check**: Run diagnostics

### Refreshing Data
Pull down on the screen to refresh statistics.

## Using Voice Commands

### Starting a Conversation

1. **Navigate to Voice tab** (🎤)
2. **Tap the microphone button** or say "VORIS"
3. **Speak your command**
4. **View response** in the conversation

### Voice Visualizer
When listening, you'll see animated bars showing VORIS is active.

### Text Input
Don't want to speak? Type your command in the text field and tap send.

### Example Commands
- "What's the weather?"
- "Calculate 15% of 200"
- "Play my music"
- "What's my CPU usage?"
- "Show system status"
- "Set timer for 5 minutes"

## Media Playback

### Playing Media

1. **Navigate to Media tab** (▶️)
2. **Enter source**:
   - File path: `/home/user/Music/song.mp3`
   - URL: `https://example.com/video.mp4`
3. **Tap play button**

### Playback Controls
- **Play/Pause**: Large center button
- **Previous/Next**: Side buttons
- **Seek**: Drag the progress slider
- **Volume**: Adjust with volume slider

### Quick Access
Use shortcuts to browse:
- Music Library
- Video Library
- File Browser

## System Monitoring

### Real-Time Metrics

View current system performance:
- **CPU Usage**: Processor load percentage
- **Memory Usage**: RAM utilization
- **Disk Usage**: Storage space used
- **Network**: Connection status

### System Health

The health card shows overall system status:
- 🟢 **Green**: Everything running smoothly
- 🟠 **Orange**: Minor issues detected
- 🔴 **Red**: Critical problems

### Module Status

See which VORIS modules are enabled:
- ✅ **Enabled**: Module is active
- ❌ **Disabled**: Module is off

### System Actions
- **Run Diagnostics**: Full system check
- **View Logs**: See system logs
- **Clear Cache**: Free up space

## Settings & Configuration

### Connection Settings

**Server URL**: Where VORIS backend is running
- Change this to connect to different VORIS instances
- Format: `http://hostname:port`

**Connection Status**: Shows if connected

### Appearance

**Dark Mode**: Toggle between light and dark themes
- Dark mode is easier on the eyes in low light
- Light mode is better in bright environments

### Features

**Voice Assistant**: Enable/disable voice commands
**Notifications**: Toggle system notifications

### About

View app version and access help resources.

## Tips & Tricks

### 🚀 Performance
- Keep VORIS backend updated
- Close unused apps on mobile for better performance
- Use Wi-Fi instead of cellular for faster response

### 🔒 Security
- Use HTTPS if accessing remotely
- Keep server URL private
- Don't expose VORIS to public internet without security

### 💡 Best Practices
- Start with simple commands to learn VORIS
- Use voice commands for hands-free operation
- Check system monitor regularly for issues
- Update both UI and backend together

### 🎨 Customization
- Choose your preferred theme (light/dark)
- Adjust volume to comfortable levels
- Organize media libraries for quick access

## Troubleshooting

### Cannot Connect

**Problem**: Red disconnected status

**Solutions**:
1. ✅ Ensure VORIS backend is running
2. ✅ Check server URL in Settings
3. ✅ For mobile: use computer's IP, not localhost
4. ✅ Check firewall settings
5. ✅ Verify both devices on same network

**Test**: Open browser and go to `http://YOUR_SERVER:8080/health`

### Voice Not Working

**Problem**: Voice commands not responding

**Solutions**:
1. ✅ Check microphone permissions
2. ✅ Ensure Voice Assistant enabled in Settings
3. ✅ Try text commands to verify connection
4. ✅ Restart the app

### Media Won't Play

**Problem**: Media playback fails

**Solutions**:
1. ✅ Verify file path or URL is correct
2. ✅ Check file format is supported
3. ✅ Ensure VORIS has file access
4. ✅ Try a different media file

### Slow Performance

**Problem**: App is laggy or slow

**Solutions**:
1. ✅ Close other apps
2. ✅ Check network connection
3. ✅ Restart VORIS backend
4. ✅ Clear app cache
5. ✅ Update to latest version

### Screen Issues

**Problem**: UI looks wrong or doesn't fit

**Solutions**:
1. ✅ Try rotating device
2. ✅ Restart the app
3. ✅ Update to latest version
4. ✅ Check display settings

## Keyboard Shortcuts

### Desktop (Windows/Linux)

- `Ctrl+R`: Refresh dashboard
- `Ctrl+M`: Go to media player
- `Ctrl+V`: Go to voice assistant
- `Ctrl+S`: Open settings
- `Ctrl+Q`: Quit app

### Navigation

- `Tab`: Move between elements
- `Enter`: Activate buttons
- `Esc`: Close dialogs
- Arrow keys: Navigate lists

## Accessibility

### Screen Reader Support
VORIS UI is compatible with:
- **Android**: TalkBack
- **iOS**: VoiceOver
- **Windows**: Narrator
- **Linux**: Orca

### High Contrast
Use dark mode for better contrast and readability.

### Large Text
VORIS UI respects system text size settings.

## Updates

### Checking for Updates

The app will notify you when updates are available.

### Manual Update

**Mobile (Android/iOS)**:
- Update through app store

**Desktop (Windows/Linux)**:
- Download latest version
- Replace existing installation

### What's New

Check the About section for version information and changelog.

## Support

### Getting Help

1. **Check this guide** first
2. **See SETUP_GUIDE.md** for technical issues
3. **Open GitHub issue** for bugs
4. **Contact support** for assistance

### Reporting Bugs

Include:
- Platform (Android/iOS/Windows/Linux)
- App version
- Steps to reproduce
- Screenshots if applicable
- Error messages

### Feature Requests

We'd love to hear your ideas! Submit feature requests on GitHub.

## Privacy

VORIS UI:
- ✅ Does NOT collect personal data
- ✅ Does NOT send data to third parties
- ✅ All communication is with YOUR VORIS server
- ✅ Voice commands processed locally or on your server
- ✅ No analytics or tracking

## Credits

VORIS UI built with:
- Flutter (cross-platform framework)
- Material Design 3
- Open source libraries (see pubspec.yaml)

## Version

Current version: 1.0.0

Last updated: 2026-01-31

---

**Enjoy using VORIS! 🚀**

For technical documentation, see:
- README.md - Overview and quick start
- SETUP_GUIDE.md - Detailed setup instructions
- Platform READMEs - Platform-specific guides
