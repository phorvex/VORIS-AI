#!/bin/bash

# VORIS UI - Quick Start Script
# Launches both backend API and Flutter UI in a coordinated manner

set -e

echo "========================================================================"
echo "VORIS UI Quick Start"
echo "========================================================================"

VORIS_DIR="/run/media/phorvex/PHORVEX-SSD/VORIS"
VORIS_UI_DIR="/home/phorvex/VORIS_LOCAL/voris_ui"
BACKEND_LOG="/tmp/voris_backend.log"
UI_LOG="/tmp/voris_ui.log"

# Kill any existing instances
echo -e "\n[1/4] Cleaning up any existing instances..."
pkill -f "start_backend_api.py" 2>/dev/null || true
pkill -f "voris_ui" 2>/dev/null || true
sleep 2
echo "  ✓ Previous instances cleaned"

# Start backend
echo -e "\n[2/4] Starting VORIS Backend API Server..."
cd "$VORIS_DIR"
setsid /usr/bin/python start_backend_api.py > "$BACKEND_LOG" 2>&1 &
sleep 4

# Verify backend
echo "  ✓ Backend starting (check: http://localhost:8080/health)"
if curl -s http://localhost:8080/health | grep -q "healthy"; then
    echo "  ✓ Backend API is responsive"
else
    echo "  ✗ Backend not responding yet - waiting..."
    sleep 3
fi

# Start UI
echo -e "\n[3/4] Launching Flutter UI Application..."
cd "$VORIS_UI_DIR"
./build/linux/x64/release/bundle/voris_ui > "$UI_LOG" 2>&1 &
UI_PID=$!
sleep 3

if kill -0 $UI_PID 2>/dev/null; then
    echo "  ✓ Flutter UI launched (PID: $UI_PID)"
else
    echo "  ✗ Flutter UI failed to launch"
    tail -20 "$UI_LOG"
    exit 1
fi

# Validate integration
echo -e "\n[4/4] Validating Integration..."
RESPONSE=$(curl -s -X POST http://localhost:8080/command \
  -H "Content-Type: application/json" \
  -d '{"text": "status"}')

if echo "$RESPONSE" | grep -q "success"; then
    echo "  ✓ UI-Backend integration successful"
else
    echo "  ✗ Integration test failed"
    exit 1
fi

echo -e "\n========================================================================"
echo "✓ VORIS UI is now running!"
echo ""
echo "Access Points:"
echo "  • Flutter UI: Native window (check your desktop)"
echo "  • Backend API: http://localhost:8080"
echo "  • Health Check: http://localhost:8080/health"
echo "  • Backend Log: $BACKEND_LOG"
echo "  • UI Log: $UI_LOG"
echo ""
echo "Keyboard Shortcuts in UI:"
echo "  • Alt+F4: Close application"
echo "  • Ctrl+C in terminal: Stop backend"
echo ""
echo "To stop the application:"
echo "  • Close the Flutter UI window"
echo "  • Or run: pkill -f start_backend_api.py && pkill voris_ui"
echo "========================================================================"
