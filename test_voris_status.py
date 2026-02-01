#!/usr/bin/env python3
"""
VORIS System Status Test
Tests core functionality without heavy LLM usage
"""

import sys
sys.path.insert(0, 'src')

import logging
logging.basicConfig(level=logging.WARNING)  # Reduce log noise

from voris_core import VORISCore
import time

def main():
    print("\n" + "="*70)
    print("  VORIS SYSTEM STATUS & FUNCTIONALITY TEST")
    print("="*70 + "\n")
    
    # Initialize VORIS
    print("1. Initializing VORIS Core...")
    try:
        voris = VORISCore()
        time.sleep(0.5)
        print("   ✓ VORIS Core initialized successfully")
    except Exception as e:
        print(f"   ✗ FAILED: {e}")
        return False
    
    # Check LLM
    print("\n2. Checking LLM Engine...")
    if voris.llm and voris.llm.is_available():
        print(f"   ✓ LLM Engine available (model: {voris.llm.model})")
        llm_available = True
    else:
        print("   ⚠ LLM Engine not available")
        llm_available = False
    
    # Test basic commands
    print("\n3. Testing Basic Commands...")
    test_commands = [
        ("status", "All systems"),
        ("help", "VORIS"),
        ("stats", "Version"),
        ("calculate 42 * 2", "84"),
    ]
    
    passed = 0
    for cmd, expected_text in test_commands:
        try:
            response = voris.process_text_command(cmd)
            if expected_text.lower() in response.lower():
                print(f"   ✓ '{cmd}' - Response contains '{expected_text}'")
                passed += 1
            else:
                print(f"   ✗ '{cmd}' - Response missing '{expected_text}'")
                print(f"     Got: {response[:60]}...")
        except Exception as e:
            print(f"   ✗ '{cmd}' - Error: {str(e)[:50]}")
    
    print(f"\n   Command Tests: {passed}/{len(test_commands)} passed")
    
    # Test LLM identity (quick version)
    if llm_available:
        print("\n4. Testing VORIS Identity (Quick)...")
        try:
            voris.llm.clear_history()
            # Very short prompt for quick response
            response = voris.llm.generate(
                "Say 'I am VORIS' in one sentence.",
                temperature=0.3,
                max_tokens=30
            )
            
            if response and "VORIS" in response.upper():
                print(f"   ✓ LLM identifies as VORIS")
                print(f"     Response: {response[:80]}")
            else:
                print(f"   ⚠ LLM response unclear: {response[:80]}")
        except Exception as e:
            print(f"   ✗ LLM test failed: {str(e)[:50]}")
    
    # System information
    print("\n5. System Information...")
    try:
        stats = voris.get_statistics()
        print(f"   Version: {stats.get('version')}")
        print(f"   Total Events: {stats.get('total_events', 0)}")
        print(f"   LLM Model: {stats.get('llm_model', 'N/A')}")
        print("   ✓ Statistics retrieved successfully")
    except Exception as e:
        print(f"   ✗ Failed to get statistics: {e}")
    
    # Final summary
    print("\n" + "="*70)
    print("  TEST COMPLETE")
    print("="*70)
    
    if passed >= 3:
        print("\n✓ VORIS is functioning properly!")
        print("  - Core system operational")
        print(f"  - {passed}/{len(test_commands)} commands working")
        if llm_available:
            print(f"  - LLM available ({voris.llm.model})")
        return True
    else:
        print("\n⚠ VORIS has some issues.")
        print(f"  - Only {passed}/{len(test_commands)} commands working")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
