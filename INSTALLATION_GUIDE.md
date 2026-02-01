# VORIS - Comprehensive Installation & Deployment Guide

**VORIS** (Versatile Operating & Recognition Intelligent System) is an advanced, self-managing intelligent operating system that combines:
- Multi-subsystem architecture with 12+ integrated modules
- LLM integration (Ollama + phi3.5) for natural language processing
- Web-based UI with real-time diagnostics
- REST API for cross-platform access
- Comprehensive system monitoring and self-repair

---

## Quick Start (One Command)

```bash
# Clone repository (or extract downloaded folder)
cd VORIS

# Run installation script
chmod +x install.sh
./install.sh

# Start services in separate terminals:

# Terminal 1: Start backend API
python3 start_backend_api.py

# Terminal 2: Start web server
python3 -m http.server 8001

# Terminal 3: (Optional) Start Ollama for LLM
ollama serve

# Open browser: http://localhost:8001/web_ui.html
```

---

## System Requirements

### Minimum
- **OS**: Linux, macOS, or Windows
- **Python**: 3.8+ (3.10+ recommended)
- **RAM**: 4GB minimum (8GB+ for LLM features)
- **Disk**: 2GB free space
- **Network**: Optional (for web UI and LLM)

### Recommended
- **OS**: Linux (Kali, Ubuntu 20.04+)
- **Python**: 3.10 or 3.11
- **RAM**: 8GB+ (16GB for smooth LLM inference)
- **CPU**: Multi-core processor
- **GPU**: NVIDIA CUDA-capable GPU (for faster LLM)

### For LLM Features
- **Ollama**: https://ollama.ai
- **Model**: phi3.5 (2.2GB) - pre-configured, or customize in config.yaml
- **Internet**: For model download (one-time)

---

## Installation Steps

### Step 1: Install Dependencies

#### Linux (Ubuntu/Debian/Kali)
```bash
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-dev python3-venv build-essential
sudo apt-get install -y curl  # For Ollama setup
```

#### macOS
```bash
# Install Homebrew if not present
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install dependencies
brew install python@3.11 gcc
```

#### Windows
1. Download Python 3.10+ from [python.org](https://python.org)
2. Download Visual Studio Build Tools from [visualstudio.com](https://visualstudio.com)
3. Add Python to PATH during installation

### Step 2: Clone or Download

```bash
# Option A: Clone from GitHub
git clone https://github.com/yourusername/voris.git
cd voris

# Option B: Extract downloaded ZIP
unzip voris-main.zip
cd voris-main
```

### Step 3: Run Installation Script

```bash
# Make script executable (Linux/macOS)
chmod +x install.sh

# Run installation
./install.sh

# On Windows, use Command Prompt or PowerShell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 4: (Optional) Install Ollama for LLM

```bash
# Download from https://ollama.ai

# After installation, pull model
ollama pull phi3.5

# Test Ollama
curl http://localhost:11434/api/tags
```

---

## Running VORIS

### Method 1: Quick Start (All-in-One)

```bash
chmod +x start_voris.sh
./start_voris.sh
# Opens web UI automatically at http://localhost:8001/web_ui.html
```

### Method 2: Manual Start (Recommended)

Open three terminal windows in the VORIS directory:

**Terminal 1 - Backend API:**
```bash
python3 start_backend_api.py
# Should show: "Uvicorn running on http://0.0.0.0:8000"
```

**Terminal 2 - Web Server:**
```bash
python3 -m http.server 8001
# Should show: "Serving HTTP on 0.0.0.0 port 8001"
```

**Terminal 3 - Ollama (Optional, for LLM):**
```bash
ollama serve
# Should show: "Listening on 127.0.0.1:11434"
```

Then open: **http://localhost:8001/web_ui.html**

### Method 3: Using Docker (If available)

```bash
# Build Docker image
docker build -t voris .

# Run container
docker run -p 8000:8000 -p 8001:8001 voris
```

---

## Web UI Access

### Default URL
```
http://localhost:8001/web_ui.html
```

### Available Tabs

1. **Chat Tab** - Interact with LLM
2. **Status Tab** - System health and metrics
3. **Diagnostics Tab** - Detailed system information
4. **Timeline Tab** - Historical command log
5. **Calculate Tab** - Advanced calculations

### Features
- Real-time connection indicator (green = connected)
- Per-user model selection with localStorage persistence
- Download diagnostics reports
- Submit custom commands

---

## API Reference

### Base URL
```
http://localhost:8000
```

### Health & Status Endpoints

```bash
# Health check
curl http://localhost:8000/health

# VORIS info
curl http://localhost:8000/voris/info

# System status
curl http://localhost:8000/voris/status

# Full diagnostics
curl http://localhost:8000/voris/diagnostics

# Timeline history
curl http://localhost:8000/voris/timeline

# LLM status
curl http://localhost:8000/llm/status

# Available LLM models
curl http://localhost:8000/llm/models
```

### Chat Endpoint

```bash
# Chat with LLM (with custom timeout)
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is your status?",
    "model": "phi3.5"
  }' \
  --max-time 180
```

### Command Execution

```bash
# Run system command
curl -X POST http://localhost:8000/command \
  -H "Content-Type: application/json" \
  -d '{"text": "get system status"}'

# Play media
curl -X POST http://localhost:8000/media/play \
  -H "Content-Type: application/json" \
  -d '{"source": "/path/to/file.mp3"}'

# Calculate
curl -X POST http://localhost:8000/voris/calculate \
  -H "Content-Type: application/json" \
  -d '{
    "operation": "factorial",
    "value": 20
  }'
```

---

## Configuration

### Main Config File: `config/config.yaml`

```yaml
# LLM Settings
llm:
  model: "phi3.5"           # Model to use
  host: "localhost"         # Ollama host
  port: 11434               # Ollama port
  timeout: 120              # Response timeout (seconds)
  max_tokens: 100           # Max output length

# System Settings
system:
  data_dir: "data"          # Data storage
  log_level: "INFO"         # Logging level
  auto_repair: true         # Enable self-repair

# API Settings
api:
  host: "0.0.0.0"           # Listen on all interfaces
  port: 8000                # API port
  workers: 4                # Concurrent workers
```

### Customizing LLM Model

```bash
# Use different model
ollama pull mistral        # Download mistral model
# Then update config/config.yaml: model: "mistral"
```

---

## Troubleshooting

### Web UI Won't Load
```bash
# Check backend is running
curl http://localhost:8000/health

# Check web server is running
curl http://localhost:8001/web_ui.html

# Check console for errors
# If using Firefox, press F12 for developer tools
```

### LLM Requests Timeout
```bash
# LLM on CPU can take 90-120 seconds for first response
# This is normal. Solutions:

# 1. Increase timeout in web_ui.html (change 180000 to 300000)
# 2. Use GPU acceleration (install CUDA)
# 3. Use faster model: ollama pull mistral (but less powerful)
# 4. Increase RAM available to system
```

### Ollama Connection Failed
```bash
# Check Ollama is running
curl http://localhost:11434/api/tags

# If not running:
ollama serve

# Check firewall isn't blocking port 11434
sudo netstat -tulpn | grep 11434
```

### Permission Denied on Linux
```bash
# Make scripts executable
chmod +x install.sh start_voris.sh start_backend_api.py

# Run with python3 explicitly
python3 start_backend_api.py
```

### Port Already in Use
```bash
# Find process using port 8000
sudo lsof -i :8000

# Kill process
kill -9 <PID>

# Or use different port
python3 start_backend_api.py --port 8080
```

---

## File Structure

```
voris/
├── install.sh                 # One-command installation
├── start_voris.sh             # Quick start all services
├── start_backend_api.py       # Backend API server
├── web_ui.html                # Web interface (open in browser)
├── requirements.txt           # Python dependencies
├── voris.py                   # Main entry point
├── config/
│   └── config.yaml           # Configuration file
├── src/
│   ├── voris_core.py         # Core system
│   ├── llm_engine.py         # LLM integration
│   ├── api_server.py         # REST API
│   ├── system_monitor.py     # System monitoring
│   ├── timeline_manager.py   # Command history
│   ├── perception_engine.py  # Input processing
│   ├── media_player.py       # Media playback
│   └── ... (other modules)
├── data/
│   └── voris_timeline.db     # Command history DB
├── logs/
│   └── voris.log             # System log
└── README.md                 # This file
```

---

## Development

### Running Tests

```bash
# Quick validation
python3 quick_validation.py

# Comprehensive test suite
python3 comprehensive_test_suite.py

# Individual test files
python3 test_system.py
python3 test_api.py
python3 test_integration.py
```

### Adding Custom Modules

1. Create file in `src/my_module.py`
2. Implement module class
3. Register in `voris_core.py`
4. Add API endpoint in `api_server.py` if needed
5. Test with test suite

---

## Support & Documentation

- **README**: Overview and quick start
- **START_HERE.md**: Getting started guide
- **Installation instructions**: This file
- **API Documentation**: See API Reference section above
- **Troubleshooting**: See section above
- **Source Code Comments**: Extensively documented in src/

---

## License

VORIS is provided as-is for educational and commercial use.

---

## Notes on First Run

- **First LLM response**: May take 90-120 seconds on CPU (normal for phi3.5)
- **Database creation**: Timeline.db created automatically on first run
- **Model download**: phi3.5 (2.2GB) downloads on first LLM use
- **Configuration**: All settings in config/config.yaml are customizable

---

## Performance Tips

1. **For better LLM performance**:
   - Increase available RAM
   - Use GPU if available (install CUDA)
   - Pre-warm Ollama with a request before heavy use

2. **For web UI responsiveness**:
   - Use modern browser (Chrome, Firefox, Edge)
   - Ensure 8+ Mbps internet (if API on remote server)
   - Disable browser extensions that might interfere

3. **For system stability**:
   - Monitor logs: `tail -f logs/voris.log`
   - Keep Python and Ollama updated
   - Allocate at least 2GB to each service

---

## Contributing

To contribute improvements:

1. Fork the repository
2. Create feature branch: `git checkout -b feature/my-feature`
3. Commit changes: `git commit -am 'Add my feature'`
4. Push to branch: `git push origin feature/my-feature`
5. Submit Pull Request

---

**Last Updated**: 2026-01-31
**Version**: 1.0.0
**Status**: Production-Ready ✓
