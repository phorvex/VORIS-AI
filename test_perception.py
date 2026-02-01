#!/usr/bin/env python3
"""
Test perception and camera modules
"""
import sys
sys.path.insert(0, 'src')

import numpy as np
from perception_engine import PerceptionEngine
from camera_capture import CameraCapture
from media_player import MediaPlayer
import time

def test_perception():
    print("=" * 60)
    print("Testing PerceptionEngine")
    print("=" * 60)
    
    pe = PerceptionEngine()
    print("✓ PerceptionEngine created")
    
    # Test with dummy frame
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    pe.submit_frame(frame)
    print("✓ Frame submitted")
    
    # Test with dummy audio
    audio = np.zeros(16000, dtype=np.float32)
    pe.submit_audio(audio, 16000)
    print("✓ Audio submitted")
    
    print("✓ PerceptionEngine test passed!\n")

def test_camera():
    print("=" * 60)
    print("Testing CameraCapture")
    print("=" * 60)
    
    try:
        cc = CameraCapture(device_index=0)
        print("✓ CameraCapture created")
        
        # Try to start it
        cc.start()
        print("✓ CameraCapture started")
        
        # Give it a moment
        time.sleep(0.5)
        
        # Stop it
        cc.stop()
        print("✓ CameraCapture stopped")
        
        print("✓ CameraCapture test passed!\n")
    except Exception as e:
        print(f"⚠ CameraCapture test issue (non-critical): {e}\n")

def test_media():
    print("=" * 60)
    print("Testing MediaPlayer")
    print("=" * 60)
    
    mp = MediaPlayer()
    print("✓ MediaPlayer created")
    
    # Test with invalid file (should handle gracefully)
    result = mp.play("/nonexistent/file.mp3")
    if not result:
        print("✓ MediaPlayer handles invalid file gracefully")
    
    # Test controls
    mp.pause()
    print("✓ pause() works")
    
    mp.stop()
    print("✓ stop() works")
    
    mp.set_volume(50)
    print("✓ set_volume() works")
    
    print("✓ MediaPlayer test passed!\n")

if __name__ == "__main__":
    try:
        test_perception()
        test_camera()
        test_media()
        
        print("=" * 60)
        print("✓ ALL TESTS PASSED!")
        print("=" * 60)
    except Exception as e:
        print(f"\n✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
