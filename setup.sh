#!/bin/bash
# VORIS Setup Script
# Automated installation and configuration

echo "=========================================="
echo "  VORIS Setup Script"
echo "  Version 1.0.0"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
required_version="3.9"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Error: Python 3.9 or higher is required (found $python_version)"
    exit 1
fi

echo "✓ Python $python_version detected"
echo ""

# Create virtual environment (optional)
read -p "Create a virtual environment? (recommended) [Y/n]: " create_venv
create_venv=${create_venv:-Y}

if [[ "$create_venv" =~ ^[Yy]$ ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✓ Virtual environment created and activated"
    echo ""
fi

# Install required packages
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "❌ Error installing dependencies"
    exit 1
fi
echo ""

# Create necessary directories
echo "Creating directories..."
mkdir -p data logs backups config models
echo "✓ Directories created"
echo ""

# Make voris.py executable
echo "Making VORIS executable..."
chmod +x voris.py
echo "✓ VORIS is now executable"
echo ""

# Check for voice models
echo "Checking for voice recognition models..."
if [ ! -d "models/vosk-model-en-us-0.22" ]; then
    echo "⚠ Voice recognition model not found"
    read -p "Download Vosk English model? (560MB) [Y/n]: " download_model
    download_model=${download_model:-Y}
    
    if [[ "$download_model" =~ ^[Yy]$ ]]; then
        echo "Downloading voice model..."
        mkdir -p models
        cd models
        wget https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip
        unzip -q vosk-model-en-us-0.22.zip
        rm vosk-model-en-us-0.22.zip
        cd ..
        echo "✓ Voice model downloaded"
    else
        echo "⚠ Voice interface will operate in text-only mode"
    fi
else
    echo "✓ Voice model found"
fi
echo ""

# Initialize Git repository
if [ ! -d ".git" ]; then
    echo "Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial VORIS installation"
    echo "✓ Git repository initialized"
    echo ""
fi

# Run dependency check
echo "Verifying installation..."
python3 voris.py --check-deps

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "  ✓ VORIS Installation Complete!"
    echo "=========================================="
    echo ""
    echo "To start VORIS:"
    echo "  ./voris.py"
    echo ""
    echo "For help:"
    echo "  ./voris.py --help"
    echo ""
    echo "If you created a virtual environment, activate it with:"
    echo "  source venv/bin/activate"
    echo ""
else
    echo "❌ Installation verification failed"
    exit 1
fi
