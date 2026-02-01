# VORIS - Quick Start Web Interface

## 🚀 Get Started in 30 Seconds

### 1. Open the Web UI

**Option A: Direct File** (fastest)
```
Open this file in your browser:
/run/media/phorvex/PHORVEX-SSD/VORIS/web_ui.html
```

**Option B: Via Terminal**
```bash
# Navigate to VORIS directory
cd /run/media/phorvex/PHORVEX-SSD/VORIS

# Open in default browser
xdg-open web_ui.html

# Or with a specific browser
firefox web_ui.html
chromium web_ui.html
google-chrome web_ui.html
```

**Option C: HTTP Server**
```bash
# Start Python web server
python3 -m http.server 8001 --directory /run/media/phorvex/PHORVEX-SSD/VORIS

# Then open in browser:
# http://localhost:8001/web_ui.html
```

---

## 📱 Web UI Overview

Your VORIS interface has **5 tabs**:

### 🗨️ **Chat** Tab (Default)
- **What it does:** Talk to VORIS with LLM-powered AI
- **How to use:**
  1. Type your message
  2. Press Enter or click Send
  3. Wait for response (80-90 seconds first response, then ~80s each)
- **Features:**
  - Model selector (dropdown at top)
  - Download new models
  - Per-session persistence (your choice saved)

### 📊 **Status** Tab  
- **What it does:** See real-time system health
- **Shows:**
  - CPU usage
  - Memory usage
  - Disk space
  - System uptime
  - LLM status
  - Event counts
- **Click:** "Refresh Status" button to update

### 🔧 **Diagnostics** Tab
- **What it does:** Run system health checks
- **Shows:**
  - CPU percentage
  - Memory percentage
  - Any system alerts
  - System status text
- **Click:** "Run Diagnostics" button to check

### 📜 **Timeline** Tab
- **What it does:** View system event history
- **Shows:**
  - Recent 50 events
  - Event times
  - Event types
  - Event descriptions
- **Click:** "Refresh Timeline" button

### 🧮 **Calculate** Tab
- **What it does:** Do math calculations
- **Supports:**
  - Basic: `2+2`, `10-3`, `5*6`, `20/4`
  - Functions: `sqrt(16)`, `sin(pi/2)`, `cos(0)`, `tan(pi/4)`
  - Constants: `pi`, `e`
  - Complex: `sqrt(16) + 2*pi`
- **How:** Type expression, press Enter or click Calculate

---

## 🎛️ Model Selection

### Available Models (Installed)
- **phi3.5** ✓ (2.2GB) - Active, responsive
- **neural-chat** (4.1GB) - Download option available
- **dolphin-mixtral** (26GB) - Large, needs more RAM
- **VORIS:latest** (26GB) - Very large, requires 25GB+ RAM

### Download New Model
1. Find input field at top: "model name (e.g. phi3.5)"
2. Type model name: `mistral`, `llama2`, `neural-chat`, etc.
3. Click "Download"
4. Check back later - download happens in background
5. Click "Refresh" when done

### Your Model Choice is Saved
- First time: Automatically saves to your browser
- Every time: Remembered across sessions
- Switch anytime: Select different model from dropdown

---

## 🔄 Connection Status

**Green dot (top left):**
- ✓ Green = Connected to backend, LLM ready
- ✗ Red = Backend not running or LLM unavailable

**If Red (Disconnected):**
1. Check backend is running:
   ```bash
   ps aux | grep start_backend_api
   ```
   
2. If not running, start it:
   ```bash
   cd /run/media/phorvex/PHORVEX-SSD/VORIS
   python3 start_backend_api.py > logs/backend_api.log 2>&1 &
   ```

3. Wait 3 seconds, refresh page

---

## ⚡ Performance Tips

### Fast Chat Responses
- **First message:** Takes ~90 seconds (model loads)
- **Later messages:** ~80 seconds each
- **Why:** phi3.5 is CPU-only (no GPU)
- **Normal:** You'll see system at 100% CPU during this

### Memory Usage
- **At rest:** ~40-45% of system RAM
- **During chat:** Can reach 45-50%
- **System:** 11.3GB available, phi3.5 uses ~2.2GB

### Slow Loading Pages?
- System CPU may be busy with LLM
- Wait or pause chat
- Diagnostics/Timeline/Calculate are fast

---

## 🛠️ Advanced Usage

### Via Command Line

**Test backend:**
```bash
curl http://localhost:8000/llm/status
```

**Chat via API:**
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello VORIS"}'
```

**Calculate:**
```bash
curl -X POST http://localhost:8000/voris/calculate \
  -H "Content-Type: application/json" \
  -d '{"expression":"sqrt(16)"}'
```

**Get Status:**
```bash
curl http://localhost:8000/voris/status
```

### Backend Port
- Default: `http://localhost:8000`
- To change: Edit `config/config.yaml` then restart backend

### Model Configuration
- Edit: `config/config.yaml`
- Restart backend after changes: `pkill python.*start_backend_api`

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Disconnected" message | Start backend: `cd /run/media/phorvex/PHORVEX-SSD/VORIS && python3 start_backend_api.py > logs/backend_api.log 2>&1 &` |
| Chat says "Error: ..." | Check Status tab, verify LLM model size |
| Page won't load | Check browser console (F12), verify backend running |
| Model download stuck | It's normal - can take 10-20 minutes for large models |
| Out of memory | Use smaller model (phi3.5) or close other apps |
| "Model requires..." error | Your model needs more RAM than available (11.3GB) |

---

## 📞 Support

**Common Issues:**

1. **"Model requires more system memory"**
   - Means: Model too big for 11.3GB available
   - Solution: Use phi3.5 instead, or free up RAM

2. **Chat times out (blank response)**
   - Means: LLM took >180 seconds
   - Solution: Smaller model or more patient waiting
   - Note: phi3.5 is ~80-90 seconds, normal

3. **"Failed to fetch"**
   - Means: Backend not responding
   - Solution: Restart backend, check port 8000

---

## 📚 More Information

- **Complete Docs:** `VORIS_COMPLETE_SYSTEM_READY.md`
- **System Status:** `SYSTEM_STATUS.md`
- **API Endpoints:** See "Complete Docs" above
- **Logs:** `logs/backend_api.log`

---

## ✅ Checklist

- ✓ Backend running? (green dot or `ps aux | grep start_backend_api`)
- ✓ LLM ready? (green dot shows)
- ✓ Model available? (dropdown shows phi3.5 or other)
- ✓ You can type? (input field active)
- ✓ Ready to chat! 🚀

---

**VORIS is ready. Have a conversation!** 🤖

