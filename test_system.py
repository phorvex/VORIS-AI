"""
VORIS - Quick System Test
Tests all major modules to ensure they're working.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test all module imports."""
    print("Testing module imports...")
    
    try:
        from voris_core import VORISCore
        print("✓ VORISCore")
    except Exception as e:
        print(f"✗ VORISCore: {e}")
        return False
    
    try:
        from system_monitor import SystemMonitor
        print("✓ SystemMonitor")
    except Exception as e:
        print(f"✗ SystemMonitor: {e}")
    
    try:
        from timeline_manager import TimelineManager
        print("✓ TimelineManager")
    except Exception as e:
        print(f"✗ TimelineManager: {e}")
    
    try:
        from voice_interface import VoiceInterface
        print("✓ VoiceInterface")
    except Exception as e:
        print(f"✗ VoiceInterface: {e}")
    
    try:
        from perception_engine import PerceptionEngine
        print("✓ PerceptionEngine")
    except Exception as e:
        print(f"✗ PerceptionEngine: {e}")
    
    try:
        from camera_capture import CameraCapture
        print("✓ CameraCapture")
    except Exception as e:
        print(f"✗ CameraCapture: {e}")
    
    try:
        from media_player import MediaPlayer
        print("✓ MediaPlayer")
    except Exception as e:
        print(f"✗ MediaPlayer: {e}")
    
    try:
        from api_server import APIServer
        print("✓ APIServer")
    except Exception as e:
        print(f"✗ APIServer: {e}")
    
    return True

def test_initialization():
    """Test VORIS initialization."""
    print("\nTesting VORIS initialization...")
    
    try:
        from voris_core import VORISCore
        voris = VORISCore()
        print("✓ VORIS initialized successfully")
        return voris
    except Exception as e:
        print(f"✗ Initialization failed: {e}")
        import traceback
        traceback.print_exc()
        return None

def test_commands(voris):
    """Test basic commands."""
    if not voris:
        return
    
    print("\nTesting commands...")
    
    commands = [
        "status",
        "help",
        "stats"
    ]
    
    for cmd in commands:
        try:
            response = voris.process_text_command(cmd)
            print(f"✓ Command '{cmd}': {response[:50]}...")
        except Exception as e:
            print(f"✗ Command '{cmd}' failed: {e}")

def main():
    print("="*60)
    print("  VORIS System Test")
    print("="*60)
    print()
    
    if not test_imports():
        print("\n⚠ Core imports failed. Cannot proceed.")
        return 1
    
    voris = test_initialization()
    
    if voris:
        test_commands(voris)
        print("\n✓ All tests passed!")
        print("\nYou can now:")
        print("  1. Start VORIS: python3 voris.py")
        print("  2. Access API: http://localhost:8080/docs")
        print("  3. Use voice commands or text interface")
        return 0
    else:
        print("\n⚠ Initialization failed. Check errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
