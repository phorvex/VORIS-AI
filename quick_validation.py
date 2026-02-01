#!/usr/bin/env python3
"""Quick validation after fixes - runs fast non-LLM tests."""

import os
import sys
import requests
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("="*70)
print("QUICK VALIDATION - Non-LLM Tests")
print("="*70)

# Test 1: Module imports
print("\n[1] Testing module imports...")
modules = ['voris_core', 'system_monitor', 'timeline_manager', 'llm_engine', 'api_server']
for mod in modules:
    try:
        __import__(mod)
        print(f"  ✓ {mod}")
    except Exception as e:
        print(f"  ✗ {mod}: {e}")
        sys.exit(1)

# Test 2: Core initialization
print("\n[2] Testing VORIS core...")
try:
    from voris_core import VORISCore
    voris = VORISCore()
    assert voris.system_monitor is not None
    assert voris.timeline is not None
    print("  ✓ VORISCore initialized")
except Exception as e:
    print(f"  ✗ VORISCore: {e}")
    sys.exit(1)

# Test 3: File integrity
print("\n[3] Checking required files...")
required_files = [
    'config/config.yaml',
    'voris.py',
    'start_backend_api.py',
    'web_ui.html',
    'src/voris_core.py',
    'src/api_server.py',
]
for f in required_files:
    if not Path(f).exists():
        print(f"  ✗ {f} missing")
        sys.exit(1)
    print(f"  ✓ {f}")

# Test 4: API endpoints (non-LLM)
print("\n[4] Testing API endpoints...")
endpoints = [
    ('/health', 'GET', 5),
    ('/voris/info', 'GET', 5),
    ('/voris/status', 'GET', 5),
    ('/voris/diagnostics', 'GET', 5),
    ('/voris/timeline', 'GET', 5),
    ('/llm/status', 'GET', 5),
    ('/llm/models', 'GET', 5),
]

failed = []
for endpoint, method, timeout in endpoints:
    try:
        if method == 'GET':
            response = requests.get(f'http://localhost:8000{endpoint}', timeout=timeout)
            if response.status_code == 200:
                print(f"  ✓ {endpoint}")
            else:
                print(f"  ✗ {endpoint} (HTTP {response.status_code})")
                failed.append(endpoint)
    except Exception as e:
        print(f"  ✗ {endpoint}: {str(e)[:50]}")
        failed.append(endpoint)

# Test 5: Error handling
print("\n[5] Testing error handling...")
try:
    # Test missing config handling
    from utils import load_config
    config = load_config('nonexistent.yaml')
    print("  ✓ Missing config handled gracefully")
except Exception as e:
    print(f"  ⚠ Config error: {e}")

# Test 6: Data persistence
print("\n[6] Checking data persistence...")
try:
    db_path = Path('data/voris_timeline.db')
    config_path = Path('config/config.yaml')
    if db_path.exists() and config_path.exists():
        print(f"  ✓ Timeline DB exists")
        print(f"  ✓ Config file exists")
    else:
        if not db_path.exists():
            print(f"  ⚠ Timeline DB not created yet")
        if not config_path.exists():
            print(f"  ✗ Config file missing")
except Exception as e:
    print(f"  ✗ Persistence check: {e}")

print("\n" + "="*70)
if failed:
    print(f"Status: ✗ {len(failed)} endpoints failed")
    for f in failed:
        print(f"  - {f}")
else:
    print("Status: ✓ ALL VALIDATIONS PASSED")
print("="*70 + "\n")

sys.exit(0 if not failed else 1)
