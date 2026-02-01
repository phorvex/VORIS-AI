# VORIS - Versatile Offline Responsive Intelligence System

**Version 1.0.0** | **Cross-Platform AI Assistant**

VORIS is a fully-featured AI assistant available on **iOS, Android, Windows, macOS, and Linux**. She combines advanced perception (face, voice, body language), media playback, system management, and voice interaction—all accessible from any device.

## 🌟 What Makes VORIS Special

- **🌐 Universal Access**: Use from any device—phone, tablet, computer, anywhere
- **🎭 Multi-Modal Perception**: Face recognition, voice identification, body language analysis
- **🎬 Unrestricted Media**: Play any audio/video file or stream
- **🎤 Voice Activated**: Natural language interaction with "VORIS" wake word
- **🔧 Self-Healing**: Automatic troubleshooting and repair
- **📊 Timeline Tracking**: Complete historical event logging
- **🚀 REST API**: Full HTTP API for any platform integration
- **💯 Offline Capable**: Core features work without internet

## ✨ Key Features

### Perception & Recognition
- **Face Recognition**: Detect and identify faces with confidence scoring
- **Voice Recognition**: Speaker identification and differentiation
- **Body Language**: Pose detection, movement tracking, gesture analysis
- **Pattern Detection**: Behavioral and situational pattern recognition

### Media & Entertainment
- **Audio Playback**: MP3, WAV, FLAC, AAC, OGG, M4A, WMA
- **Video Playback**: MP4, AVI, MKV, MOV, WMV, FLV, WebM
- **Streaming**: HTTP/HTTPS URLs, online media
- **Playback Controls**: Play, pause, stop, seek, volume

### System Intelligence
- **Real-time Monitoring**: CPU, memory, disk, network
- **Auto-Troubleshooting**: Detect and fix issues
- **Advanced Calculations**: Math, statistics, symbolic expressions
- **Timeline Management**: Query historical states and events
- **Self-Repair**: Automatic system recovery

### Cross-Platform Access
- **REST API**: Access from any device via HTTP
- **Voice Commands**: Natural language interaction
- **CLI**: Direct terminal interface
- **Web Interface**: Interactive API documentation

## 🚀 Quick Start (5 Minutes)

### Installation

```bash
cd VORIS
chmod +x install.sh
./install.sh
```

### Start VORIS

```bash
python3 voris.py
```

Or use the startup script:
```bash
./start_voris.sh
```

### Access from Any Device

**Local computer:**
- CLI: Already running
- Web: http://localhost:8080/docs

**Other devices (phone, tablet, etc.):**
1. Find your IP: `ip addr show | grep inet`
2. On any device: `http://<your-ip>:8080/docs`

## 📱 Platform Access

### iOS
- Safari/Chrome: `http://<server-ip>:8080/docs`
- Add to home screen for app-like experience
- Siri Shortcuts integration available

### Android
- Any browser: `http://<server-ip>:8080/docs`
- Tasker automation support
- Add to home screen

### Windows
- Browser, PowerShell, or build desktop app
- `http://localhost:8080/docs`

### macOS
- Terminal, browser, or build Swift app
- AppleScript integration

### Linux
- Native CLI support
- Browser access available
- Full system integration

## 💬 Usage Examples

### Voice Commands
```
VORIS, what's the system status?
VORIS, play /home/music/song.mp3
VORIS, pause
VORIS, troubleshoot the system
```

### Text Commands
```
status
play /path/to/video.mp4
play https://example.com/stream.mp3
pause
stop
calculate 2^10 * sqrt(144)
timeline
diagnose
help
```

### API Calls (from any device)
```bash
# Send command
curl -X POST http://localhost:8080/command \
  -H "Content-Type: application/json" \
  -d '{"text":"status"}'

# Play media
curl -X POST http://localhost:8080/media/play \
  -H "Content-Type: application/json" \
  -d '{"source":"/path/to/video.mp4"}'

# Get statistics
curl http://localhost:8080/stats
```

## 🎯 Requirements

**Minimum:**
- Python 3.8+
- 2GB RAM
- 1GB disk space

**Recommended:**
- Python 3.10+
- 4GB RAM
- 5GB disk space
- Webcam (for perception features)
- Microphone (for voice commands)

**Optional for Advanced Features:**
- VLC media player (better playback)
- GPU (faster perception processing)

## 📚 Documentation

- **[COMPLETE_GUIDE.md](COMPLETE_GUIDE.md)** - Comprehensive setup and usage
- **[CROSS_PLATFORM_GUIDE.md](CROSS_PLATFORM_GUIDE.md)** - Platform-specific access
- **[MEDIA_PLAYBACK_GUIDE.md](MEDIA_PLAYBACK_GUIDE.md)** - Media capabilities
- **[SYSTEM_STATUS.md](SYSTEM_STATUS.md)** - Implementation status

## 🔧 Configuration

Edit `config/config.yaml` to customize:

```yaml
api_server:
  enabled: true
  host: "0.0.0.0"
  port: 8080

media:
  enabled: true

perception:
  enabled: true
  face:
    enabled: true
  voice:
    enabled: true

camera:
  enabled: true
  fps: 10
```

## 🧪 Testing

```bash
# Check dependencies
python3 voris.py --check-deps

# Run system test
python3 test_system.py

# Start in interactive mode
python3 voris.py
```

## 🌐 API Endpoints

```
GET  /health          - Health check
GET  /stats           - System statistics
POST /command         - Execute command
POST /media/play      - Play audio/video
POST /media/pause     - Pause playback
POST /media/stop      - Stop playback
POST /media/seek      - Seek position
POST /media/volume    - Set volume
```

Interactive documentation: `http://localhost:8080/docs`

## 🎓 Examples

### Play Music from Phone
1. Open browser: `http://<server-ip>:8080/docs`
2. Expand `/media/play` endpoint
3. Enter file path or URL
4. Click "Execute"

### Voice Control
```
You: "VORIS, play my playlist"
VORIS: "Playing media."

You: "VORIS, what's the CPU usage?"
VORIS: "CPU usage is at 23 percent."
```

### Automation Script
```python
import requests

# Control VORIS from Python
r = requests.post("http://localhost:8080/command",
    json={"text": "status"})
print(r.json()["response"])
```

## 🔐 Security

**For local use:**
- Default configuration is fine
- API accessible on local network only

**For internet access:**
- Use VPN (Tailscale, WireGuard)
- Or add authentication middleware
- Or use reverse proxy with HTTPS

## 🤝 Philosophy

VORIS is designed with these principles:

- **User Freedom**: You control what she can do
- **No Restrictions**: Play any media, access any feature
- **Privacy First**: All processing is local
- **Helpful, Not Judgemental**: She assists without imposing limits
- **Technical Excellence**: High quality, reliable code

## 🆘 Troubleshooting

**Can't access from other devices:**
```bash
sudo ufw allow 8080  # Linux firewall
```

**Media won't play:**
```bash
sudo apt install vlc  # Install VLC
```

**Import errors:**
```bash
python3 voris.py --check-deps  # Check what's missing
pip install <missing-package>
```

## 🚀 What's Included

- ✅ Voice interface with wake word detection
- ✅ System monitoring and diagnostics
- ✅ Timeline tracking and history
- ✅ Troubleshooting engine
- ✅ Calculation engine
- ✅ Self-repair system
- ✅ Face recognition (NEW)
- ✅ Voice recognition (NEW)
- ✅ Body language analysis (NEW)
- ✅ Pattern detection (NEW)
- ✅ Camera capture (NEW)
- ✅ Media playback (NEW)
- ✅ REST API server (NEW)
- ✅ Cross-platform access (NEW)

## 📈 Status

**Current Version:** 1.0.0
**Status:** Production Ready ✅
**Platform Support:** iOS, Android, Windows, macOS, Linux
**Last Updated:** January 30, 2026

## 📄 License

See [LICENSE](LICENSE) file for details.

---

**VORIS - Your versatile AI assistant, available everywhere.**
```bash
chmod +x voris.py
```

5. **Run VORIS:**
```bash
./voris.py
```

## Usage

### Interactive Mode

Start VORIS in interactive mode:
```bash
./voris.py
```

Available commands:
- `status` - Show system status
- `diagnose` - Run system diagnostics
- `timeline` - Show recent events
- `calculate <expression>` - Perform calculation
- `help` - Show help information
- `stats` - Show system statistics
- `exit` - Shutdown VORIS

### Voice Commands

Say "VORIS" followed by your command:
- "VORIS, what is the system status?"
- "VORIS, calculate the factorial of 100"
- "VORIS, what was installed yesterday?"
- "VORIS, troubleshoot the system"
- "VORIS, what time is it?"

### Command-Line Options

```bash
# Show system status
./voris.py --status

# Run diagnostics
./voris.py --diagnose

# Perform calculation
./voris.py --calculate "2^100"

# Show timeline events
./voris.py --timeline

# Check dependencies
./voris.py --check-deps

# Start without voice interface
./voris.py --no-voice

# Set log level
./voris.py --log-level DEBUG
```

## Architecture

VORIS consists of several integrated modules:

### System Monitor (`system_monitor.py`)
- Real-time system metrics collection
- Resource usage tracking
- Process monitoring
- Package management interface

### Troubleshooting Engine (`troubleshooting_engine.py`)
- Automatic issue detection
- Root cause analysis
- Repair automation
- Knowledge base of solutions

### Timeline Manager (`timeline_manager.py`)
- Event logging and tracking
- System state snapshots
- Temporal queries
- Historical analysis

### Voice Interface (`voice_interface.py`)
- Offline speech recognition (Vosk)
- Text-to-speech synthesis (pyttsx3)
- Natural language understanding
- Wake word detection

### Calculation Engine (`calculation_engine.py`)
- Arithmetic operations
- Symbolic mathematics (SymPy)
- Statistical analysis
- Unit conversions
- Financial calculations

### Self-Repair Module (`self_repair.py`)
- File integrity verification
- Git-based version control
- Automatic backups
- System rollback capabilities

### VORIS Core (`voris_core.py`)
- Central orchestration
- Module integration
- Command routing
- State management

## Configuration

Edit `config/config.yaml` to customize VORIS behavior:

```yaml
system:
  log_level: "INFO"
  data_retention_days: 90
  auto_backup: true

system_monitor:
  poll_interval_seconds: 5
  thresholds:
    cpu_warning: 85.0
    memory_warning: 85.0
    disk_warning: 90.0

voice:
  enabled: true
  wake_word: "voris"
  continuous_mode: false

troubleshooting:
  auto_troubleshoot: true
  auto_repair: true
```

## Examples

### System Status Query
```python
> status
VORIS: All systems operating optimally. CPU usage at 23%, 
       memory at 45%, and disk space at 67% capacity.
```

### Mathematical Calculation
```python
> calculate integrate x^2 from 0 to 10
VORIS: The result is 333.333333.
```

### Timeline Query
```python
> timeline
VORIS: In the last 24 hours, I recorded 47 events. This includes 
       3 package installations, 12 configuration changes.
```

### Troubleshooting
```python
> diagnose
VORIS: I found 2 issues. I was able to automatically resolve 1 of them. 
       1 issue requires manual attention.
```

## Troubleshooting

### Voice Interface Not Working
1. Check if audio libraries are installed: `./voris.py --check-deps`
2. Install missing dependencies: `pip install vosk pyttsx3 sounddevice`
3. Download voice model (see installation section)
4. Test without voice: `./voris.py --no-voice`

### Permission Errors
Some operations require elevated privileges:
```bash
sudo ./voris.py
```

### Database Errors
Reset the timeline database:
```bash
rm data/voris_timeline.db
./voris.py
```

## Development

### Project Structure
```
VORIS/
├── voris.py              # Main entry point
├── src/                  # Source code
│   ├── voris_core.py     # Core system
│   ├── system_monitor.py # System monitoring
│   ├── troubleshooting_engine.py
│   ├── timeline_manager.py
│   ├── voice_interface.py
│   ├── calculation_engine.py
│   ├── self_repair.py
│   └── utils.py          # Utilities
├── config/               # Configuration
│   └── config.yaml
├── data/                 # Data storage
├── logs/                 # Log files
├── backups/              # System backups
└── requirements.txt      # Dependencies
```

### Running Tests
Each module includes self-test functionality:
```bash
python src/system_monitor.py
python src/calculation_engine.py
python src/timeline_manager.py
```

## Security

VORIS operates entirely offline and does not:
- Send data to external servers
- Require internet connectivity
- Collect telemetry or analytics
- Share information with third parties

All data remains on your local system.

## Performance

Typical resource usage:
- CPU: <5% (idle), 10-30% (active)
- RAM: 200-500MB
- Disk: ~10GB (including models)

## Limitations

- **Language Support**: Currently English only
- **Voice Recognition**: Accuracy depends on acoustic environment
- **System Scope**: Limited to the host device
- **Package Management**: OS-specific implementations
- **Complex Repairs**: Some issues require manual intervention

## Contributing

VORIS is designed to be extensible. To add new features:

1. Create a new module in `src/`
2. Integrate with `voris_core.py`
3. Add configuration options to `config.yaml`
4. Update documentation

## License

See LICENSE file for details.

## Credits

VORIS was inspired by:
- **Gideon** from "The Flash" - Analytical prowess and timeline management
- **Jarvis** from "Iron Man" - Friendly assistance and system control

## Support

For issues, questions, or suggestions:
- Check the troubleshooting section above
- Review log files in `logs/voris.log`
- Enable debug logging: `./voris.py --log-level DEBUG`

## Changelog

### Version 1.0.0 (January 30, 2026)
- Initial release
- Core system monitoring
- Automatic troubleshooting
- Voice interface
- Timeline management
- Calculation engine
- Self-repair mechanisms

---

**VORIS - Your Offline AI Assistant**

*"Analytical. Helpful. Always Available."*
