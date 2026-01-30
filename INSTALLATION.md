# VORIS Installation and Testing Guide

## Quick Installation

### Method 1: Automated Setup (Recommended)

```bash
cd /run/media/phorvex/PHORVEX-SSD/VORIS
chmod +x setup.sh
./setup.sh
```

This will:
- Check Python version
- Create virtual environment (optional)
- Install all dependencies
- Create necessary directories
- Download voice models (optional)
- Initialize Git repository
- Verify installation

### Method 2: Manual Installation

```bash
cd /run/media/phorvex/PHORVEX-SSD/VORIS

# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Create directories
mkdir -p data logs backups config models

# Make executable
chmod +x voris.py

# Verify installation
./voris.py --check-deps
```

## Testing VORIS

### 1. Basic Functionality Test

Test core functionality without voice:
```bash
./voris.py --no-voice
```

Try these commands:
```
> status
> calculate 2 + 2
> calculate factorial of 10
> timeline
> help
> exit
```

### 2. System Monitoring Test

Check system status:
```bash
./voris.py --status
```

Expected output:
```
All systems operating optimally. CPU usage at XX%, 
memory at XX%, and disk space at XX% capacity.
```

### 3. Calculation Engine Test

Test various calculations:
```bash
# Basic arithmetic
./voris.py --calculate "2^100"
./voris.py --calculate "sqrt(144)"

# Factorial
./voris.py --calculate "100!"

# Unit conversion
./voris.py --calculate "100 kilometers to miles"
```

### 4. Diagnostics Test

Run system diagnostics:
```bash
./voris.py --diagnose
```

This will:
- Check system resources
- Verify package integrity
- Analyze system logs
- Report any issues found

### 5. Timeline Test

View recent events:
```bash
./voris.py --timeline
```

### 6. Interactive Mode Test

```bash
./voris.py
```

In interactive mode, test:
```
> status                           # System status
> calculate integrate x^2 from 0 to 10   # Calculus
> timeline                         # Recent events
> diagnose                         # Run diagnostics
> stats                            # Show statistics
> help                             # Show help
> exit                             # Exit
```

### 7. Voice Interface Test (If Models Installed)

```bash
./voris.py
```

Say: "VORIS, what is the system status?"

If voice recognition doesn't work:
- Check microphone is connected
- Verify voice model is installed in `models/`
- Check audio dependencies: `./voris.py --check-deps`

## Module Testing

Test individual modules:

### System Monitor
```bash
python3 src/system_monitor.py
```

Expected output:
- System information
- CPU, memory, disk metrics
- Top processes
- 10 seconds of monitoring data

### Timeline Manager
```bash
python3 src/timeline_manager.py
```

Expected output:
- Event creation
- Snapshot creation
- Event retrieval
- Statistics

### Calculation Engine
```bash
python3 src/calculation_engine.py
```

Expected output:
- Multiple calculation tests
- Different calculation types
- Execution times

### Troubleshooting Engine
```bash
python3 src/troubleshooting_engine.py
```

Expected output:
- Diagnostic results
- Issue detection
- Resolution attempts

### Voice Interface
```bash
python3 src/voice_interface.py
```

Expected output:
- Text command processing test
- Intent parsing
- Entity extraction
- Statistics

### Self-Repair Module
```bash
python3 src/self_repair.py
```

Expected output:
- Integrity verification
- Checksum updates
- Backup listing
- Git commit log

## Troubleshooting Installation Issues

### Issue: Python version too old
```bash
# Check version
python3 --version

# Install Python 3.9+ if needed
# On Ubuntu/Debian:
sudo apt update
sudo apt install python3.9 python3.9-venv python3.9-dev

# On macOS:
brew install python@3.9
```

### Issue: pip install fails
```bash
# Upgrade pip
python3 -m pip install --upgrade pip

# Install with verbose output
pip install -v -r requirements.txt

# Install packages individually if bulk install fails
pip install psutil
pip install pyyaml
pip install numpy
# etc.
```

### Issue: Audio libraries fail to install
```bash
# On Ubuntu/Debian:
sudo apt-get install portaudio19-dev python3-pyaudio

# On macOS:
brew install portaudio
pip install pyaudio

# On Fedora:
sudo dnf install portaudio-devel
```

### Issue: Voice recognition not working
```bash
# Download model manually
mkdir -p models
cd models
wget https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip
unzip vosk-model-en-us-0.22.zip
cd ..

# Update config to point to model
# Edit config/config.yaml:
# voice:
#   recognition:
#     model_path: "models/vosk-model-en-us-0.22"
```

### Issue: Permission denied errors
```bash
# Make voris.py executable
chmod +x voris.py

# For system operations that require root
sudo ./voris.py
```

### Issue: Database errors
```bash
# Reset database
rm data/voris_timeline.db

# Restart VORIS
./voris.py
```

## Performance Testing

### CPU and Memory Usage
```bash
# Monitor VORIS resource usage
./voris.py &
VORIS_PID=$!

# In another terminal
watch -n 1 "ps aux | grep voris"

# Or use top
top -p $VORIS_PID

# Stop VORIS
kill $VORIS_PID
```

### Response Time Testing
```bash
# Test command execution times
time ./voris.py --status
time ./voris.py --calculate "2^1000"
time ./voris.py --diagnose
```

## Advanced Testing

### Stress Test
```bash
# Start VORIS
./voris.py

# In interactive mode, run multiple commands rapidly
> calculate 100!
> status
> timeline
> calculate integrate x^2 from 0 to 100
> diagnose
> stats
```

### Long-Running Test
```bash
# Start VORIS and leave running
./voris.py

# Let it run for several hours
# Monitor:
# - Memory usage (should remain stable)
# - Log file size (logs/voris.log)
# - Database size (data/voris_timeline.db)
```

### Backup and Restore Test
```python
# In Python:
from src.self_repair import SelfRepair

repair = SelfRepair('/run/media/phorvex/PHORVEX-SSD/VORIS')

# Create backup
backup_id = repair.create_backup("Test backup")
print(f"Created: {backup_id}")

# List backups
backups = repair.list_backups()
print(f"Total backups: {len(backups)}")

# Restore from backup
# repair.restore_backup(backup_id)
```

## Validation Checklist

- [ ] Python 3.9+ installed
- [ ] All required dependencies installed
- [ ] voris.py is executable
- [ ] Directory structure created
- [ ] Configuration file exists
- [ ] Can run `./voris.py --check-deps` without errors
- [ ] Can run `./voris.py --status` and get response
- [ ] Can perform calculations
- [ ] Can view timeline
- [ ] Can run diagnostics
- [ ] Interactive mode works
- [ ] Voice interface works (if models installed)
- [ ] Logs are being created in logs/
- [ ] Database is created in data/
- [ ] No error messages in logs

## Next Steps After Installation

1. **Review Configuration**
   - Edit `config/config.yaml`
   - Adjust monitoring intervals
   - Set alert thresholds
   - Configure voice settings

2. **Create Initial Snapshot**
   ```bash
   ./voris.py
   # In interactive mode:
   > voris create snapshot
   ```

3. **Set Up Scheduled Tasks** (optional)
   ```bash
   # Add to crontab for hourly diagnostics
   crontab -e
   # Add line:
   # 0 * * * * /path/to/VORIS/voris.py --diagnose >> /path/to/VORIS/logs/cron.log 2>&1
   ```

4. **Explore Features**
   - Try different voice commands
   - Perform complex calculations
   - Query timeline with natural language
   - Let system monitoring run for a day
   - Review collected metrics

## Getting Help

If you encounter issues:

1. Check logs: `tail -f logs/voris.log`
2. Run with debug logging: `./voris.py --log-level DEBUG`
3. Verify dependencies: `./voris.py --check-deps`
4. Test individual modules as shown above
5. Review README.md for known limitations
6. Check VORIS_SPECIFICATION.md for technical details

## Success Indicators

VORIS is working correctly if:

- ✓ No errors in `./voris.py --check-deps`
- ✓ System status shows actual metrics
- ✓ Calculations return correct results
- ✓ Timeline shows events
- ✓ Diagnostics complete without crashes
- ✓ Interactive mode responds to commands
- ✓ Log file contains INFO messages (not just ERRORs)
- ✓ Database file is created and growing
- ✓ Voice interface responds (if enabled and configured)

Congratulations! VORIS is now fully operational and ready to assist you.
