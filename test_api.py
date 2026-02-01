#!/usr/bin/env python3
"""
Test API server endpoints
"""
import sys
sys.path.insert(0, 'src')

import time
import requests
from api_server import APIServer
from voris_core import VORISCore

def test_api_server():
    print("=" * 60)
    print("Testing API Server")
    print("=" * 60)
    
    # Start VORIS core
    print("Initializing VORIS...")
    voris = VORISCore()
    
    # Start the API server
    print("Starting API server...")
    voris.start()
    
    # Give server time to start
    time.sleep(2)
    
    base_url = "http://localhost:8080"
    
    try:
        # Test health endpoint
        print("\nTesting /health endpoint...")
        response = requests.get(f"{base_url}/health", timeout=5)
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
        print("  ✓ Health check passed")
        
        # Test stats endpoint
        print("\nTesting /stats endpoint...")
        response = requests.get(f"{base_url}/stats", timeout=5)
        print(f"  Status: {response.status_code}")
        data = response.json()
        print(f"  Version: {data.get('version')}")
        print(f"  API Server: {data.get('api_server')}")
        assert response.status_code == 200
        print("  ✓ Stats endpoint passed")
        
        # Test command endpoint
        print("\nTesting /command endpoint...")
        response = requests.post(
            f"{base_url}/command",
            json={"text": "status"},
            timeout=5
        )
        print(f"  Status: {response.status_code}")
        data = response.json()
        print(f"  Success: {data.get('success')}")
        print(f"  Result (truncated): {data.get('result', '')[:100]}...")
        assert response.status_code == 200
        assert data["success"] == True
        print("  ✓ Command endpoint passed")
        
        # Test media endpoints
        print("\nTesting /media/pause endpoint...")
        response = requests.post(f"{base_url}/media/pause", timeout=5)
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        assert response.status_code == 200
        print("  ✓ Media pause endpoint passed")
        
        print("\nTesting /media/stop endpoint...")
        response = requests.post(f"{base_url}/media/stop", timeout=5)
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        assert response.status_code == 200
        print("  ✓ Media stop endpoint passed")
        
        print("\nTesting /media/volume endpoint...")
        response = requests.post(
            f"{base_url}/media/volume",
            json={"volume": 75},
            timeout=5
        )
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        assert response.status_code == 200
        print("  ✓ Media volume endpoint passed")
        
        print("\n" + "=" * 60)
        print("✓ ALL API TESTS PASSED!")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("\n✗ Could not connect to API server")
        print("  Make sure the server is running on port 8080")
        return False
    except Exception as e:
        print(f"\n✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        print("\nStopping VORIS...")
        voris.stop()
        time.sleep(1)
    
    return True

if __name__ == "__main__":
    success = test_api_server()
    sys.exit(0 if success else 1)
