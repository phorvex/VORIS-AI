# VORIS Mobile & Web Client Guide

## Overview
VORIS provides a REST API that enables access from any device (iOS, Android, Windows, macOS, Linux, web browsers).

## Quick Start

### 1. Start VORIS API Server
```bash
python3 voris.py
```

The API server runs on `http://0.0.0.0:8080` by default.

### 2. Access from Any Device

#### Web Browser
Open: `http://<your-server-ip>:8080/docs`

This provides an interactive API interface (Swagger UI) to:
- Send commands
- Control media playback
- Check system status
- View statistics

#### Mobile Apps (iOS/Android)

**Option 1: Browser Access**
- Open your device's web browser
- Navigate to `http://<server-ip>:8080/docs`
- Use the interactive interface

**Option 2: Custom App**
Build a native app that makes HTTP requests to:
```
POST http://<server-ip>:8080/command
Body: {"text": "status"}
```

**Option 3: PWA (Progressive Web App)**
- Access the web interface
- Add to home screen for app-like experience

#### Desktop Apps (Windows/macOS/Linux)

**Option 1: Web Interface**
Use any browser to access the API docs.

**Option 2: Python Client**
```python
import requests

BASE_URL = "http://localhost:8080"

# Send command
response = requests.post(f"{BASE_URL}/command", json={"text": "status"})
print(response.json())

# Play media
response = requests.post(f"{BASE_URL}/media/play", json={"source": "/path/to/file.mp4"})
```

**Option 3: Native Integration**
Build desktop apps (Electron, Qt, etc.) that call the REST API.

## API Endpoints

### Core Endpoints

**Health Check**
```
GET /health
```

**System Statistics**
```
GET /stats
```

**Send Command**
```
POST /command
Body: {"text": "your command here"}
```

### Media Playback

**Play Audio/Video**
```
POST /media/play
Body: {"source": "file_path_or_url"}
```

**Pause**
```
POST /media/pause
```

**Stop**
```
POST /media/stop
```

**Seek**
```
POST /media/seek
Body: {"seconds": 30.0}
```

**Volume**
```
POST /media/volume
Body: {"volume": 75}
```

## Configuration

Edit `config/config.yaml`:

```yaml
api_server:
  enabled: true
  host: "0.0.0.0"  # Listen on all interfaces
  port: 8080       # Change if needed
```

## Security Notes

- By default, the API listens on all interfaces (`0.0.0.0`)
- For production, use authentication middleware
- Consider using HTTPS with a reverse proxy (nginx, Caddy)
- Restrict firewall access to trusted networks

## Network Setup

### Local Network Access
1. Find your server's IP: `ip addr show` (Linux) or `ipconfig` (Windows)
2. Ensure firewall allows port 8080
3. Connect from any device on the same network

### Internet Access
1. Set up port forwarding on your router (8080 → server IP)
2. Use a dynamic DNS service for a stable hostname
3. **Strongly recommended**: Add authentication and HTTPS

## Media Playback Features

VORIS can play:
- Local files (any path accessible to the server)
- Remote URLs (HTTP/HTTPS streams)
- Common formats: MP3, MP4, AVI, MKV, WAV, FLAC, etc.

The system automatically:
- Validates sources before playback
- Handles both local and remote media
- Provides playback controls (play/pause/stop/seek/volume)

## Example Client Apps

### Simple HTML/JavaScript Client
```html
<!DOCTYPE html>
<html>
<head>
    <title>VORIS Remote</title>
</head>
<body>
    <h1>VORIS Remote Control</h1>
    <input id="cmd" type="text" placeholder="Enter command">
    <button onclick="sendCommand()">Send</button>
    <div id="response"></div>
    
    <h2>Media</h2>
    <input id="media" type="text" placeholder="File path or URL">
    <button onclick="playMedia()">Play</button>
    <button onclick="pauseMedia()">Pause</button>
    <button onclick="stopMedia()">Stop</button>

    <script>
        const API = "http://localhost:8080";
        
        async function sendCommand() {
            const text = document.getElementById("cmd").value;
            const res = await fetch(`${API}/command`, {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({text})
            });
            const data = await res.json();
            document.getElementById("response").innerText = data.response;
        }
        
        async function playMedia() {
            const source = document.getElementById("media").value;
            await fetch(`${API}/media/play`, {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({source})
            });
        }
        
        async function pauseMedia() {
            await fetch(`${API}/media/pause`, {method: "POST"});
        }
        
        async function stopMedia() {
            await fetch(`${API}/media/stop`, {method: "POST"});
        }
    </script>
</body>
</html>
```

### iOS Shortcut
1. Create new shortcut
2. Add "Get Contents of URL" action
3. URL: `http://<server>:8080/command`
4. Method: POST
5. Request Body: JSON `{"text": "status"}`

### Android Tasker
1. Create HTTP Request task
2. URL: `http://<server>:8080/command`
3. Method: POST
4. Body: `{"text": "%command"}`

## Troubleshooting

**Cannot connect from other devices:**
- Check firewall settings
- Verify server is listening on 0.0.0.0
- Ensure devices are on same network

**Media won't play:**
- Check if VLC is installed on server
- Verify file path or URL is valid
- Check server logs for errors

**API server won't start:**
- Check if port 8080 is already in use
- Install FastAPI: `pip install fastapi uvicorn`
- Check logs in `logs/voris.log`

## Platform-Specific Notes

### iOS
- Use Safari or Chrome
- Can create home screen shortcuts
- Siri Shortcuts can trigger API calls

### Android
- Any browser works
- Tasker can automate API calls
- Can build native app with React Native/Flutter

### Windows
- PowerShell can call API: `Invoke-RestMethod`
- Build .NET/WPF apps
- Use browser interface

### macOS
- AppleScript can call API
- Build Swift/SwiftUI apps
- Use browser interface

### Linux
- `curl` command-line access
- Build GTK/Qt apps
- Use browser interface
