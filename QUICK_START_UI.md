# 🚀 Quick Start: Run VORIS AI with UI

## Current Status

✅ **VORIS AI Backend**: Ready  
⚠️ **Flutter UI**: Requires Flutter SDK installation

---

## Option 1: Install Flutter & Run Complete System (Recommended)

### Install Flutter SDK (One-time setup):

```bash
# Quick installation via Snap (easiest)
sudo snap install flutter --classic

# Verify installation
flutter doctor

# Accept Android licenses (if needed)
flutter doctor --android-licenses
```

### Start Complete System:

```bash
cd /run/media/phorvex/PHORVEX-SSD/VORIS
./start_voris_with_ui.sh
```

This will:
1. ✅ Start VORIS Backend API (http://localhost:8080)
2. ✅ Start Flutter UI (Desktop window)

---

## Option 2: Run Backend Only (No Flutter needed)

### Start VORIS Backend:

```bash
cd /run/media/phorvex/PHORVEX-SSD/VORIS
python3 voris.py
```

### Access via:
- **API Documentation**: http://localhost:8080/docs
- **Command Line**: Interactive terminal interface
- **API Endpoints**: Use curl or any HTTP client

### Test the API:

```bash
# Health check
curl http://localhost:8080/health

# Get system stats
curl http://localhost:8080/stats

# Send command
curl -X POST http://localhost:8080/command \
  -H "Content-Type: application/json" \
  -d '{"command": "status"}'
```

---

## Quick Demo Without Flutter

### Test VORIS AI Right Now:

```bash
cd /run/media/phorvex/PHORVEX-SSD/VORIS

# Run quick test
python3 -c "
import sys
sys.path.insert(0, 'src')
from voris_core import VORISCore
voris = VORISCore()
print('\n✓ VORIS AI is ready!')
print('\nTesting commands:')
print('1. Status:', voris.process_text_command('status')[:100], '...')
print('2. Help:', voris.process_text_command('help')[:100], '...')
print('3. Calc:', voris.process_text_command('calculate 50 * 2'))
"
```

---

## System Architecture

```
┌─────────────────────────────────────────┐
│         VORIS AI Backend                │
│  - LLM (Neural-Chat via Ollama)        │
│  - System Monitoring                    │
│  - API Server (Port 8080)               │
│  - Voice Interface                      │
│  - Media Player                         │
└──────────────┬──────────────────────────┘
               │
               │ REST API
               │
┌──────────────▼──────────────────────────┐
│         Flutter UI (Optional)           │
│  - Dashboard                            │
│  - Voice Interface                      │
│  - Media Controls                       │
│  - System Monitoring                    │
│  - Settings                             │
└─────────────────────────────────────────┘
```

---

## Flutter Installation Times

- **Snap install**: ~5 minutes
- **First setup**: ~10 minutes (downloading dependencies)
- **First run**: ~2-3 minutes (building app)
- **Subsequent runs**: ~30 seconds

---

## Platforms Supported

The Flutter UI can run on:
- ✅ **Linux** (Desktop - ready now)
- ✅ **Android** (Build APK)
- ✅ **Windows** (Desktop)
- ✅ **iOS** (Requires Mac + Xcode)

---

## Next Steps

1. **Install Flutter** (if you want the UI):
   ```bash
   sudo snap install flutter --classic
   ```

2. **Run the complete system**:
   ```bash
   ./start_voris_with_ui.sh
   ```

3. **Or just use the backend**:
   ```bash
   python3 voris.py
   ```

---

## Need Help?

- 📄 Full documentation: [voris_ui/SETUP_GUIDE.md](voris_ui/SETUP_GUIDE.md)
- 🧪 Run tests: `python3 test_system.py`
- 📚 API docs: http://localhost:8080/docs (after starting backend)

---

**The AI is ready to use right now - the UI is optional but enhances the experience!**
