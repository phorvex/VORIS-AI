# VORIS - Complete Setup & Usage Guide

## What is VORIS?

VORIS (Versatile Offline Responsive Intelligence System) is a fully-featured AI assistant designed to work across **all platforms** - iOS, Android, Windows, macOS, and Linux. She can:

- Monitor and control your system
- Play audio and video files
- Recognize faces, voices, and body language
- Perform complex calculations
- Track system timeline and events
- Self-diagnose and repair issues
- Respond to voice and text commands
- Provide cross-platform API access

## Quick Start (5 Minutes)

### 1. Installation

```bash
cd VORIS
chmod +x install.sh
./install.sh
```

This installs all dependencies and sets up VORIS.

### 2. Start VORIS

```bash
python3 voris.py
```

Or use the startup script:
```bash
./start_voris.sh
```

### 3. Access from Any Device

**On the same computer:**
- Interactive CLI is already running
- API: http://localhost:8080/docs

**From other devices:**
1. Find your computer's IP:
   ```bash
   ip addr show | grep "inet " | grep -v 127.0.0.1
   ```
2. On any device, open browser: `http://<your-ip>:8080/docs`

## Platform-Specific Access

### iOS

**Option 1: Browser**
- Open Safari
- Navigate to `http://<server-ip>:8080/docs`
- Bookmark for quick access
- Add to home screen (⊕ icon → "Add to Home Screen")

**Option 2: Siri Shortcuts**
- Create shortcut with "Get Contents of URL"
- URL: `http://<server-ip>:8080/command`
- Method: POST
- Body: `{"text": "your command"}`

**Option 3: Native App**
- Build with Swift/SwiftUI
- Use URLSession to call API endpoints

### Android

**Option 1: Browser**
- Open Chrome/Firefox
- Navigate to `http://<server-ip>:8080/docs`
- Add to home screen

**Option 2: Tasker**
- HTTP Request action
- URL: `http://<server-ip>:8080/command`
- Method: POST
- Body: `{"text": "%command"}`

**Option 3: Native App**
- Build with Kotlin/Java or React Native
- Use Retrofit/OkHttp for API calls

### Windows

**Option 1: Browser**
- Any browser → `http://localhost:8080/docs`

**Option 2: PowerShell**
```powershell
Invoke-RestMethod -Uri "http://localhost:8080/command" `
  -Method POST `
  -Body '{"text":"status"}' `
  -ContentType "application/json"
```

**Option 3: Desktop App**
- Build with .NET/WPF, Electron, or Qt
- Call REST API directly

### macOS

**Option 1: Browser**
- Any browser → `http://localhost:8080/docs`

**Option 2: Terminal**
```bash
curl -X POST http://localhost:8080/command \
  -H "Content-Type: application/json" \
  -d '{"text":"status"}'
```

**Option 3: AppleScript**
```applescript
do shell script "curl -X POST http://localhost:8080/command -H 'Content-Type: application/json' -d '{\"text\":\"status\"}'"
```

**Option 4: Native App**
- Build with Swift/SwiftUI
- Use URLSession for API calls

### Linux

**Option 1: CLI** (Already running)
```bash
python3 voris.py
```

**Option 2: Browser**
- Any browser → `http://localhost:8080/docs`

**Option 3: Terminal/Scripts**
```bash
curl -X POST http://localhost:8080/command \
  -H "Content-Type: application/json" \
  -d '{"text":"play /path/to/video.mp4"}'
```

**Option 4: Desktop App**
- Build with GTK, Qt, or Electron
- Call REST API

## Core Commands

### Voice Commands
```
VORIS, what's the system status?
VORIS, play /home/music/song.mp3
VORIS, pause
VORIS, what time is it?
VORIS, troubleshoot the system
```

### Text Commands
```
status
play <file_path_or_url>
pause
stop
calculate 2+2*3
timeline
diagnose
help
exit
```

### API Endpoints

**Send Command:**
```bash
POST /command
{"text": "your command"}
```

**Play Media:**
```bash
POST /media/play
{"source": "/path/to/file.mp4"}
```

**Control Playback:**
```bash
POST /media/pause
POST /media/stop
POST /media/seek {"seconds": 30.0}
POST /media/volume {"volume": 75}
```

**System Info:**
```bash
GET /health
GET /stats
```

## Media Playback

### Supported Formats

**Audio:** MP3, WAV, FLAC, AAC, OGG, M4A, WMA
**Video:** MP4, AVI, MKV, MOV, WMV, FLV, WebM

### Usage Examples

**Local file:**
```bash
play /home/videos/movie.mp4
```

**Remote URL:**
```bash
play https://example.com/video.mp4
```

**Via API:**
```bash
curl -X POST http://localhost:8080/media/play \
  -H "Content-Type: application/json" \
  -d '{"source":"http://example.com/audio.mp3"}'
```

## Advanced Features

### Face Recognition
- Register faces: Use camera module
- Automatic identification in real-time
- Confidence scoring

### Voice Recognition
- Speaker identification
- Multiple voice profiles
- Real-time audio processing

### Body Language Analysis
- Pose detection
- Movement tracking
- Gesture recognition

### Pattern Recognition
- Behavioral patterns
- Anomaly detection
- Context awareness

## Network Setup

### Local Network (Same WiFi)
1. Ensure VORIS is running
2. Find server IP: `ip addr`
3. On any device: `http://<server-ip>:8080`

### Internet Access (Remote)
1. **Port Forwarding:**
   - Router settings → Forward port 8080 to server IP
   - Use dynamic DNS for stable hostname

2. **VPN:** (Recommended for security)
   - Use Tailscale, WireGuard, or OpenVPN
   - Access via VPN tunnel

3. **Reverse Proxy:** (For HTTPS)
   - Install Caddy or nginx
   - Configure SSL/TLS

## Configuration

Edit `config/config.yaml`:

```yaml
api_server:
  enabled: true
  host: "0.0.0.0"  # Listen on all interfaces
  port: 8080

media:
  enabled: true

perception:
  enabled: true
  face:
    enabled: true
  voice:
    enabled: true
  body_language:
    enabled: true

camera:
  enabled: true
  fps: 10
```

## Troubleshooting

### Cannot connect from other devices
```bash
# Check firewall
sudo ufw allow 8080

# Verify server is listening
netstat -tuln | grep 8080
```

### VLC media playback not working
```bash
# Install VLC
sudo apt install vlc  # Debian/Ubuntu
sudo dnf install vlc  # Fedora
brew install vlc      # macOS
```

### API server won't start
```bash
# Check if port is in use
lsof -i :8080

# Try different port in config.yaml
```

### Camera not working
```bash
# Check camera device
ls /dev/video*

# Test camera
ffplay /dev/video0
```

## Security Best Practices

1. **Firewall:** Only allow trusted networks
2. **Authentication:** Add auth middleware for production
3. **HTTPS:** Use reverse proxy with SSL
4. **VPN:** For remote access
5. **Updates:** Keep VORIS and dependencies updated

## Development & Customization

### Adding Custom Commands

Edit `src/voris_core.py`:

```python
def process_text_command(self, command: str) -> str:
    if command.lower().startswith('my_command'):
        # Your custom logic
        return "Custom response"
```

### Adding API Endpoints

Edit `src/api_server.py`:

```python
@app.post("/my_endpoint")
def my_endpoint():
    return {"result": "custom"}
```

### Extending Perception

Edit `src/perception_engine.py`:

```python
class CustomRecognizer:
    def analyze(self, data):
        # Your custom recognition logic
        pass
```

## System Requirements

**Minimum:**
- Python 3.8+
- 2GB RAM
- 1GB disk space

**Recommended:**
- Python 3.10+
- 4GB RAM
- 5GB disk space
- Webcam (for perception)
- Microphone (for voice)

**Optional:**
- GPU (for faster perception)
- VLC (for better media playback)

## Support & Resources

- **Logs:** `logs/voris.log`
- **Configuration:** `config/config.yaml`
- **Documentation:** `*.md` files in root directory
- **Test System:** `python3 test_system.py`
- **Check Dependencies:** `python3 voris.py --check-deps`

## Common Use Cases

### 1. Home Automation
```bash
# Control lights, media, etc via VORIS API
curl -X POST http://voris:8080/command \
  -d '{"text":"turn on living room lights"}'
```

### 2. Remote Monitoring
```bash
# Check system status from anywhere
curl http://voris:8080/stats
```

### 3. Media Server
```bash
# Play media on server from any device
curl -X POST http://voris:8080/media/play \
  -d '{"source":"/media/movies/film.mp4"}'
```

### 4. Security Camera
- Enable perception + camera
- Face recognition alerts
- Timeline tracking

### 5. Personal Assistant
- Voice commands
- Calculations
- System management

## Next Steps

1. **Try voice commands:** "VORIS, status"
2. **Test media playback:** `play /path/to/file`
3. **Access from phone:** Open browser to API docs
4. **Enable perception:** Configure camera and face recognition
5. **Integrate with other tools:** Use API in scripts/apps

---

**VORIS is designed to be helpful, flexible, and respectful of your freedom. She works for you, not against you.**
