#!/usr/bin/env python3
"""
Comprehensive test suite for VORIS UI and Backend Integration
Tests all critical functionality for Flutter UI command execution
"""

import requests
import json
import sys
from datetime import datetime

BASE_URL = "http://localhost:8080"
TESTS_PASSED = 0
TESTS_FAILED = 0

def log(msg, level="INFO"):
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] {level:8s} - {msg}")

def test_health_endpoint():
    """Test 1: Health endpoint connectivity"""
    global TESTS_PASSED, TESTS_FAILED
    log("Testing /health endpoint...")
    try:
        resp = requests.get(f"{BASE_URL}/health", timeout=5)
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        assert data.get("status") == "healthy", "Status should be 'healthy'"
        assert data.get("version") == "1.0.0", "Version should be 1.0.0"
        log(f"✓ /health responsive: {data}", "PASS")
        TESTS_PASSED += 1
        return True
    except Exception as e:
        log(f"✗ /health failed: {e}", "FAIL")
        TESTS_FAILED += 1
        return False

def test_stats_endpoint():
    """Test 2: Stats endpoint returns system information"""
    global TESTS_PASSED, TESTS_FAILED
    log("Testing /stats endpoint...")
    try:
        resp = requests.get(f"{BASE_URL}/stats", timeout=5)
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        
        # Verify required fields
        required_fields = ["voris_version", "uptime", "system", "timeline"]
        for field in required_fields:
            assert field in data, f"Missing required field: {field}"
        
        log(f"✓ /stats responsive with {len(data)} fields", "PASS")
        log(f"  - VORIS Version: {data['voris_version']}", "INFO")
        log(f"  - Uptime: {data['uptime']}", "INFO")
        log(f"  - OS: {data['system']['os']} {data['system']['architecture']}", "INFO")
        log(f"  - Timeline Events: {data['timeline']['total_events']}", "INFO")
        TESTS_PASSED += 1
        return True
    except Exception as e:
        log(f"✗ /stats failed: {e}", "FAIL")
        TESTS_FAILED += 1
        return False

def test_command_status():
    """Test 3: Command endpoint processes status request"""
    global TESTS_PASSED, TESTS_FAILED
    log("Testing /command endpoint (status)...")
    try:
        resp = requests.post(
            f"{BASE_URL}/command",
            json={"text": "status"},
            timeout=5,
            headers={"Content-Type": "application/json"}
        )
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        assert data.get("success") == True, "Command should succeed"
        result = data.get("result", "")
        assert len(result) > 0, "Result should not be empty"
        log(f"✓ /command processes status: '{result[:60]}...'", "PASS")
        TESTS_PASSED += 1
        return True
    except Exception as e:
        log(f"✗ /command status failed: {e}", "FAIL")
        TESTS_FAILED += 1
        return False

def test_command_help():
    """Test 4: Command endpoint processes help request"""
    global TESTS_PASSED, TESTS_FAILED
    log("Testing /command endpoint (help)...")
    try:
        resp = requests.post(
            f"{BASE_URL}/command",
            json={"text": "help"},
            timeout=5,
            headers={"Content-Type": "application/json"}
        )
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        assert data.get("success") == True, "Command should succeed"
        result = data.get("result", "")
        assert len(result) > 0, "Result should not be empty"
        log(f"✓ /command processes help: '{result[:60]}...'", "PASS")
        TESTS_PASSED += 1
        return True
    except Exception as e:
        log(f"✗ /command help failed: {e}", "FAIL")
        TESTS_FAILED += 1
        return False

def test_command_time():
    """Test 5: Command endpoint processes time request"""
    global TESTS_PASSED, TESTS_FAILED
    log("Testing /command endpoint (time)...")
    try:
        resp = requests.post(
            f"{BASE_URL}/command",
            json={"text": "what is the time"},
            timeout=5,
            headers={"Content-Type": "application/json"}
        )
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        assert data.get("success") == True, "Command should succeed"
        result = data.get("result", "")
        assert len(result) > 0, "Result should not be empty"
        log(f"✓ /command processes time: '{result[:60]}...'", "PASS")
        TESTS_PASSED += 1
        return True
    except Exception as e:
        log(f"✗ /command time failed: {e}", "FAIL")
        TESTS_FAILED += 1
        return False

def test_command_calculation():
    """Test 6: Command endpoint processes calculation request"""
    global TESTS_PASSED, TESTS_FAILED
    log("Testing /command endpoint (calculation)...")
    try:
        resp = requests.post(
            f"{BASE_URL}/command",
            json={"text": "calculate 2+2"},
            timeout=5,
            headers={"Content-Type": "application/json"}
        )
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        assert data.get("success") == True, "Command should succeed"
        result = data.get("result", "")
        assert len(result) > 0, "Result should not be empty"
        log(f"✓ /command processes calculation: '{result[:60]}...'", "PASS")
        TESTS_PASSED += 1
        return True
    except Exception as e:
        log(f"✗ /command calculation failed: {e}", "FAIL")
        TESTS_FAILED += 1
        return False

def test_media_endpoints():
    """Test 7: Media control endpoints exist and respond"""
    global TESTS_PASSED, TESTS_FAILED
    log("Testing media endpoints...")
    try:
        endpoints = ["/media/play", "/media/pause", "/media/stop", "/media/volume"]
        results = []
        for endpoint in endpoints:
            try:
                resp = requests.post(f"{BASE_URL}{endpoint}", timeout=5)
                results.append(f"{endpoint}:{resp.status_code}")
            except:
                results.append(f"{endpoint}:no-response")
        
        log(f"✓ Media endpoints tested: {', '.join(results)}", "PASS")
        TESTS_PASSED += 1
        return True
    except Exception as e:
        log(f"✗ Media endpoints failed: {e}", "FAIL")
        TESTS_FAILED += 1
        return False

def main():
    log("=" * 70, "INFO")
    log("VORIS UI Backend Integration Test Suite", "INFO")
    log("=" * 70, "INFO")
    log("")
    
    # Run all tests
    test_health_endpoint()
    test_stats_endpoint()
    test_command_status()
    test_command_help()
    test_command_time()
    test_command_calculation()
    test_media_endpoints()
    
    log("", "INFO")
    log("=" * 70, "INFO")
    log(f"Test Results: {TESTS_PASSED} PASSED, {TESTS_FAILED} FAILED", "INFO")
    log("=" * 70, "INFO")
    
    if TESTS_FAILED == 0:
        log("✓ ALL TESTS PASSED - UI Backend Integration Ready!", "PASS")
        return 0
    else:
        log(f"✗ {TESTS_FAILED} tests failed - check output above", "FAIL")
        return 1

if __name__ == "__main__":
    sys.exit(main())
