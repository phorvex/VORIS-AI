#!/bin/bash
# VORIS Complete System Startup Script
# Starts both the AI backend and Flutter UI

set -e

VORIS_DIR="/run/media/phorvex/PHORVEX-SSD/VORIS"
UI_DIR="$VORIS_DIR/voris_ui"

echo "=========================================="
echo "  VORIS Complete System Startup"
echo "=========================================="
echo ""

# Check if Flutter is installed
if ! command -v flutter &> /dev/null; then
    echo "⚠️  Flutter is not installed!"
    echo ""
    echo "To install Flutter on Linux:"
    echo ""
    echo "Option 1 - Snap (Recommended):"
    echo "  sudo snap install flutter --classic"
    echo ""
    echo "Option 2 - Manual Installation:"
    echo "  1. Download Flutter SDK from https://docs.flutter.dev/get-started/install"
    echo "  2. Extract and add to PATH"
    echo "  3. Run: flutter doctor"
    echo ""
    echo "After installing Flutter, run this script again."
    echo ""
    FLUTTER_INSTALLED=false
else
    echo "✓ Flutter SDK found: $(flutter --version | head -1)"
    FLUTTER_INSTALLED=true
fi

echo ""
echo "Step 1: Starting VORIS Backend..."
echo "-------------------------------------------"

cd "$VORIS_DIR"

# Check if already running
if curl -s http://localhost:8080/health > /dev/null 2>&1; then
    echo "✓ VORIS Backend already running on http://localhost:8080"
else
    # Start VORIS backend in a new terminal
    echo "  Starting VORIS API server..."
    
    # Try to start in a new terminal window
    if command -v gnome-terminal &> /dev/null; then
        gnome-terminal -- bash -c "cd '$VORIS_DIR' && python3 voris.py; exec bash" &
        echo "  ✓ Started in new terminal (gnome-terminal)"
    elif command -v xterm &> /dev/null; then
        xterm -e "cd '$VORIS_DIR' && python3 voris.py; bash" &
        echo "  ✓ Started in new terminal (xterm)"
    elif command -v konsole &> /dev/null; then
        konsole -e "cd '$VORIS_DIR' && python3 voris.py; bash" &
        echo "  ✓ Started in new terminal (konsole)"
    else
        echo "  ⚠️  No terminal emulator found"
        echo "  Please manually run in another terminal: cd '$VORIS_DIR' && python3 voris.py"
        read -p "  Press Enter when VORIS backend is running..."
    fi
    
    # Wait for backend to start
    echo "  Waiting for backend to start..."
    for i in {1..30}; do
        if curl -s http://localhost:8080/health > /dev/null 2>&1; then
            echo "  ✓ Backend is running!"
            break
        fi
        sleep 1
        echo -n "."
    done
    echo ""
fi

echo ""
echo "Step 2: VORIS UI"
echo "-------------------------------------------"

if [ "$FLUTTER_INSTALLED" = true ]; then
    cd "$UI_DIR"
    
    # Install dependencies if needed
    if [ ! -d ".dart_tool" ]; then
        echo "  Installing Flutter dependencies..."
        flutter pub get
    fi
    
    echo ""
    echo "  Starting Flutter UI..."
    echo "  Available devices:"
    flutter devices | grep -E "^\s*•" || echo "    No devices found"
    echo ""
    echo "  Launching on Linux desktop..."
    flutter run -d linux
else
    echo "⚠️  Cannot start UI - Flutter not installed"
    echo ""
    echo "VORIS Backend is running on: http://localhost:8080"
    echo "You can access the API documentation at: http://localhost:8080/docs"
fi

echo ""
echo "=========================================="
echo "  Startup Complete"
echo "=========================================="
