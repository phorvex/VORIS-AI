#!/bin/bash
# VORIS Installation and Setup Script (Cross-Platform)

set -e

echo "=================================="
echo "  VORIS Installation & Setup"
echo "=================================="
echo ""

# Detect OS
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="linux"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macos"
else
    OS="windows"
fi

echo "Detected OS: $OS"
echo ""

# Python version check
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo "Found Python $PYTHON_VERSION"
echo ""

# Create virtual environment if not exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created."
else
    echo "Virtual environment already exists."
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
if [[ "$OS" == "windows" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip
echo ""

# Install core dependencies
echo "Installing core dependencies..."
pip install -r requirements.txt
echo ""

# OS-specific dependencies
if [[ "$OS" == "linux" ]]; then
    echo "Linux detected - checking system dependencies..."
    
    # Check for required system packages
    if command -v apt-get &> /dev/null; then
        echo "Detected apt package manager."
        echo "You may need to install: python3-dev libportaudio2 libsndfile1 vlc"
        echo "Run: sudo apt-get install python3-dev libportaudio2 libsndfile1 vlc"
    elif command -v dnf &> /dev/null; then
        echo "Detected dnf package manager."
        echo "You may need to install: python3-devel portaudio-devel libsndfile vlc"
        echo "Run: sudo dnf install python3-devel portaudio-devel libsndfile vlc"
    fi
    
elif [[ "$OS" == "macos" ]]; then
    echo "macOS detected - checking Homebrew dependencies..."
    
    if command -v brew &> /dev/null; then
        echo "Installing system dependencies via Homebrew..."
        brew install portaudio libsndfile vlc || true
    else
        echo "Homebrew not found. Install from: https://brew.sh"
        echo "Then run: brew install portaudio libsndfile vlc"
    fi
fi
echo ""

# Create required directories
echo "Creating required directories..."
mkdir -p data logs backups config models
echo "Directories created."
echo ""

# Download Vosk model (optional)
if [ ! -d "models/vosk-model-small-en-us-0.15" ]; then
    echo "Downloading Vosk speech recognition model (optional)..."
    echo "This may take a few minutes..."
    
    cd models
    wget -q --show-progress https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip || curl -OL https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
    
    if [ -f "vosk-model-small-en-us-0.15.zip" ]; then
        unzip -q vosk-model-small-en-us-0.15.zip
        rm vosk-model-small-en-us-0.15.zip
        echo "Vosk model downloaded and extracted."
    else
        echo "WARNING: Could not download Vosk model. Voice recognition will use simulation mode."
    fi
    
    cd ..
else
    echo "Vosk model already exists."
fi
echo ""

# Test import of critical modules
echo "Testing Python dependencies..."
python3 -c "import psutil, yaml, numpy; print('✓ Core dependencies OK')" || echo "⚠ Some core dependencies missing"
python3 -c "import cv2; print('✓ OpenCV OK')" 2>/dev/null || echo "⚠ OpenCV not available (perception features limited)"
python3 -c "import mediapipe; print('✓ MediaPipe OK')" 2>/dev/null || echo "⚠ MediaPipe not available (body language analysis disabled)"
python3 -c "import face_recognition; print('✓ face_recognition OK')" 2>/dev/null || echo "⚠ face_recognition not available (face recognition disabled)"
python3 -c "import vlc; print('✓ python-vlc OK')" 2>/dev/null || echo "⚠ python-vlc not available (media playback will use system default)"
python3 -c "import fastapi, uvicorn; print('✓ FastAPI OK')" 2>/dev/null || echo "⚠ FastAPI not available (API server disabled)"
echo ""

echo "=================================="
echo "  Installation Complete!"
echo "=================================="
echo ""
echo "To start VORIS:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run: python3 voris.py"
echo ""
echo "For help: python3 voris.py --help"
echo "To check dependencies: python3 voris.py --check-deps"
echo ""
echo "API Server will be available at: http://0.0.0.0:8080"
echo "API docs will be at: http://0.0.0.0:8080/docs"
echo ""
