# VORIS - Media Playback & Cross-Platform Access

## User-Friendly Media Capabilities

VORIS (she) is designed to handle audio and video playback seamlessly across all your devices. Here's what she can do:

### What She Can Play

**Audio Formats:**
- MP3, WAV, FLAC, AAC, OGG, M4A, WMA
- Streaming audio (HTTP/HTTPS URLs)
- Podcasts and internet radio

**Video Formats:**
- MP4, AVI, MKV, MOV, WMV, FLV, WebM
- Streaming video (HTTP/HTTPS URLs)
- Most common codecs and containers

### How to Use Media Playback

**Voice Commands:**
- "VORIS, play [file path or URL]"
- "VORIS, pause"
- "VORIS, stop"

**Text Commands:**
- `play /path/to/video.mp4`
- `play https://example.com/audio.mp3`
- `pause`
- `stop`

**Via API (from any device):**
```bash
curl -X POST http://your-server:8080/media/play \
  -H "Content-Type: application/json" \
  -d '{"source": "/path/to/media.mp4"}'
```

### Source Flexibility

She accepts:
- **Local files:** Full file paths on the server's filesystem
- **Network URLs:** Direct links to audio/video files
- **Streaming sources:** HTTP/HTTPS streams

### No Arbitrary Restrictions

VORIS is designed to be as open and flexible as possible:
- She'll attempt to play any valid media source you provide
- She doesn't enforce artificial format restrictions
- She uses the best available backend (VLC when available, system default otherwise)
- She validates sources for technical correctness (not content)

**Important:** While she aims for maximum compatibility, playback depends on:
1. Whether the file format is supported by the underlying media backend
2. Whether the source is accessible from the server
3. System codecs and hardware capabilities

### Seamless Experience

When you ask her to play something:
1. She validates the source is reachable
2. She starts playback immediately
3. She responds with natural language confirmation
4. She provides controls for pause/stop/seek/volume

### Cross-Platform Access

She's available on:
- **iOS:** Via web interface or custom app
- **Android:** Via web interface or custom app
- **Windows:** Desktop app, CLI, or web interface
- **macOS:** Desktop app, CLI, or web interface
- **Linux:** Native CLI, desktop app, or web interface
- **Web:** Any modern browser

### User Convenience Features

- **Auto-format detection:** She figures out what you're playing
- **Graceful fallbacks:** If one backend fails, she tries another
- **Clear feedback:** She tells you if something can't be played and why
- **No login required:** (By default - security is your choice)
- **Works offline:** Local files play without internet
- **Works online:** Streams from the web when connected

### Example Scenarios

**Scenario 1: Local music library**
```
You: "VORIS, play /home/music/favorite-album/track1.mp3"
VORIS: "Playing media."
```

**Scenario 2: YouTube video (with youtube-dl)**
```
You: "VORIS, play https://youtube.com/watch?v=..."
VORIS: "Playing media."
```

**Scenario 3: Podcast stream**
```
You: "VORIS, play https://podcast.example.com/episode.mp3"
VORIS: "Playing media."
```

**Scenario 4: From your phone**
- Open browser: `http://your-server:8080/docs`
- Click `/media/play` endpoint
- Enter file path or URL
- Click "Execute"
- Media plays on server (or streams to device if configured)

### Technical Note on "No Limitations"

When we say "no limitations," we mean:
- ✓ She doesn't artificially restrict file types
- ✓ She doesn't block content categories
- ✓ She doesn't enforce DRM or region locks
- ✓ She attempts playback of anything technically valid

However, natural limitations apply:
- The underlying codec must be installed
- The source must be accessible to the server
- Legal restrictions in your jurisdiction still apply
- Network bandwidth may affect streaming quality

### Privacy & Control

- All playback happens on your server (or locally)
- No telemetry or reporting to external services
- You control what sources are accessible
- You can restrict network access as needed

---

## Quick Setup for All Platforms

### 1. Install VORIS (One-Time Setup)
```bash
# Clone or download VORIS
cd VORIS
chmod +x install.sh
./install.sh
```

### 2. Start VORIS
```bash
source venv/bin/activate
python3 voris.py
```

### 3. Access from Any Device

**Same Network:**
- Find server IP: `ip addr` or `ipconfig`
- Open browser on any device
- Navigate to `http://<server-ip>:8080/docs`

**From Anywhere:**
- Set up port forwarding (router settings)
- Use dynamic DNS for easy access
- Optional: Add HTTPS with reverse proxy

### 4. Use It

**Desktop/Laptop:**
- Open terminal: `python3 voris.py` (interactive mode)
- Or use web interface

**Mobile:**
- Open browser: `http://<server-ip>:8080/docs`
- Bookmark for quick access
- Add to home screen (works like an app)

**Smart Home:**
- Integrate with Home Assistant, Node-RED, etc.
- Use HTTP requests to control playback

---

## Safety & Responsibility

VORIS is a tool that respects user freedom and choice. She's designed to be helpful without imposing restrictions. However:

- You are responsible for the content you access
- Respect copyright and licensing terms
- Follow laws and regulations in your area
- Use responsibly and ethically

She's here to serve you, not judge you, within the bounds of technical capability and legal compliance.
