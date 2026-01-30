# VORIS - Versatile Offline Responsive Intelligence System

**Version 1.0.0**

VORIS is an advanced AI assistant designed for complete offline operation. Inspired by Gideon from "The Flash" and Jarvis from "Iron Man," VORIS provides sophisticated system management, troubleshooting, calculations, and voice interaction capabilities—all without requiring an internet connection.

## Features

### Core Capabilities
- **🖥️ System Monitoring**: Real-time monitoring of CPU, memory, disk, and network usage
- **🔧 Automatic Troubleshooting**: Detects and repairs system issues automatically
- **📊 Timeline Management**: Complete historical tracking of system events and states
- **🎤 Voice Interface**: Offline voice recognition and natural language interaction
- **🧮 Advanced Calculations**: Complex mathematical, statistical, and financial computations
- **🔄 Self-Repair**: Version control, rollback capabilities, and integrity verification
- **📈 Predictive Analytics**: Forecast resource usage and potential issues

### Key Features
- ✅ **100% Offline**: No internet connection required for core functionality
- ✅ **Self-Healing**: Automatic detection and repair of system issues
- ✅ **Voice Activated**: Responds to "VORIS" wake word
- ✅ **Timeline Aware**: Query historical system states and events
- ✅ **Intelligent Troubleshooting**: Root cause analysis and automated fixes
- ✅ **Version Control**: Git-based system snapshots and rollbacks

## Installation

### Requirements
- Python 3.9 or higher
- Linux, macOS, or Windows
- 4GB RAM minimum (8GB recommended)
- 10GB free disk space

### Quick Start

1. **Clone or extract VORIS to your desired location**

2. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

3. **Install optional voice models (for offline speech recognition):**
```bash
# Download Vosk model (e.g., for English)
wget https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip
unzip vosk-model-en-us-0.22.zip -d models/
```

4. **Make VORIS executable:**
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
