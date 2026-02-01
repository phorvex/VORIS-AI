#!/usr/bin/env python3
"""
Quick VORIS LLM Test - Focused test on core LLM functionality
"""

import sys
sys.path.insert(0, 'src')

from voris_core import VORISCore
import time

def test_voris_identity():
    print("\n" + "="*70)
    print("  VORIS LLM IDENTITY & PERSONALITY TEST")
    print("="*70 + "\n")
    
    print("Initializing VORIS...")
    voris = VORISCore()
    time.sleep(1)
    
    if not voris.llm or not voris.llm.is_available():
        print("✗ LLM not available. Cannot proceed with test.")
        return False
    
    print(f"✓ VORIS initialized with LLM model: {voris.llm.model}\n")
    
    # Clear history for clean test
    voris.llm.clear_history()
    
    # Test direct LLM chat with VORIS identity
    print("-" * 70)
    print("Test 1: Direct LLM Identity Test")
    print("-" * 70)
    
    prompt = "Hello! Please tell me your name in one sentence."
    print(f"\nUser: {prompt}")
    
    response = voris.llm.chat(
        prompt,
        system_context="You are VORIS. Respond briefly and always identify yourself as VORIS."
    )
    
    print(f"VORIS: {response}\n")
    
    if "VORIS" in response.upper():
        print("✓ PASS: VORIS correctly identified itself")
        test1_pass = True
    else:
        print("✗ FAIL: VORIS did not identify itself")
        test1_pass = False
    
    # Test 2: Capabilities description
    print("\n" + "-" * 70)
    print("Test 2: Capabilities Description")
    print("-" * 70)
    
    voris.llm.clear_history()
    
    prompt2 = "What can you do? Please list your main capabilities in 2-3 sentences."
    print(f"\nUser: {prompt2}")
    
    response2 = voris.llm.chat(
        prompt2,
        system_context="You are VORIS with system monitoring, calculations, and troubleshooting capabilities."
    )
    
    print(f"VORIS: {response2}\n")
    
    keywords = ["monitor", "system", "calculation", "assist", "help"]
    found = [k for k in keywords if k.lower() in response2.lower()]
    
    if len(found) >= 2:
        print(f"✓ PASS: Mentioned capabilities ({', '.join(found)})")
        test2_pass = True
    else:
        print(f"✗ FAIL: Few capabilities mentioned (found: {found})")
        test2_pass = False
    
    # Test 3: Basic system integration
    print("\n" + "-" * 70)
    print("Test 3: System Command Integration")
    print("-" * 70)
    
    commands = [
        ("status", "system status"),
        ("help", "VORIS"),
        ("stats", "Version"),
    ]
    
    test3_pass = True
    for cmd, expected in commands:
        print(f"\nCommand: {cmd}")
        response = voris.process_text_command(cmd)
        print(f"Response: {response[:100]}...")
        
        if expected.lower() in response.lower():
            print(f"✓ Contains '{expected}'")
        else:
            print(f"✗ Missing '{expected}'")
            test3_pass = False
    
    # Summary
    print("\n" + "="*70)
    print("  TEST SUMMARY")
    print("="*70)
    
    total = 3
    passed = sum([test1_pass, test2_pass, test3_pass])
    
    print(f"\nPassed: {passed}/{total}")
    
    if passed == total:
        print("\n✓ ALL TESTS PASSED!")
        print("VORIS is correctly identifying itself and functioning properly.")
        return True
    else:
        print("\n⚠ Some tests failed. VORIS may need adjustments.")
        return False

if __name__ == "__main__":
    success = test_voris_identity()
    exit(0 if success else 1)
