#!/bin/bash
# VORIS Startup Script

echo "Starting VORIS..."
echo "================="
echo ""

cd "$(dirname "$0")"

# Start VORIS in background
python3 voris.py &
VORIS_PID=$!

echo "VORIS started with PID: $VORIS_PID"
echo ""
echo "Waiting for API server to start..."
sleep 5

# Check if process is running
if kill -0 $VORIS_PID 2>/dev/null; then
    echo "✓ VORIS is running"
    echo ""
    echo "Access points:"
    echo "  - Interactive CLI: Already running in background"
    echo "  - API Server: http://localhost:8080"
    echo "  - API Docs: http://localhost:8080/docs"
    echo ""
    echo "To stop VORIS: kill $VORIS_PID"
    echo "To view logs: tail -f logs/voris.log"
    echo ""
    echo "VORIS is now available on all devices in your network."
    echo "Find your IP with: ip addr show | grep inet"
else
    echo "✗ VORIS failed to start. Check logs/voris.log"
    exit 1
fi
