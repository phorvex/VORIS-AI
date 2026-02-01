#!/bin/bash
# VORIS Complete System Launcher
# Starts both VORIS Backend and Flutter UI

# Add Flutter to PATH
export PATH="$HOME/dev/flutter/bin:$PATH"

VORIS_DIR="/run/media/phorvex/PHORVEX-SSD/VORIS"
UI_DIR="$VORIS_DIR/voris_ui"

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║          VORIS Complete System Launcher                    ║"
echo "║        (AI Backend + Flutter UI)                          ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Step 1: Check if backend is already running
echo "📡 Checking VORIS Backend..."
if curl -s http://localhost:8080/health > /dev/null 2>&1; then
    echo "✓ VORIS Backend already running on http://localhost:8080"
else
    echo "🚀 Starting VORIS Backend..."
    cd "$VORIS_DIR"
    # Start in background, suppress most output
    python3 voris.py > /tmp/voris_backend.log 2>&1 &
    BACKEND_PID=$!
    echo "   Backend PID: $BACKEND_PID"
    
    # Wait for backend to be ready
    echo "   Waiting for backend to initialize..."
    for i in {1..30}; do
        if curl -s http://localhost:8080/health > /dev/null 2>&1; then
            echo "✓ Backend is ready!"
            break
        fi
        sleep 1
        echo -n "."
    done
    echo ""
fi

echo ""
echo "🎨 Launching Flutter UI..."
echo "   This will open in a new window..."
echo ""

cd "$UI_DIR"

# Make sure dependencies are installed
if [ ! -d ".dart_tool" ]; then
    echo "📦 Installing Flutter dependencies..."
    flutter pub get > /dev/null 2>&1
fi

# Launch Flutter app
flutter run -d linux

echo ""
echo "✓ Launcher Complete"
