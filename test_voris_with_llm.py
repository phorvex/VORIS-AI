#!/usr/bin/env python3
"""
Comprehensive test of VORIS with Neural-Chat LLM integration.
Tests both keyword commands and natural language queries.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from voris_core import VORISCore
import json

def test_voris_with_llm():
    """Test VORIS commands with LLM fallback."""
    print("\n" + "="*70)
    print("VORIS - Neural-Chat LLM Integration Test")
    print("="*70 + "\n")
    
    # Initialize VORIS
    print("Initializing VORIS...")
    voris = VORISCore()
    print("✓ VORIS initialized\n")
    
    # Check LLM status
    print("LLM Status:")
    print(f"  Enabled: {voris.llm is not None}")
    if voris.llm:
        print(f"  Available: {voris.llm.is_available()}")
        print(f"  Model: {voris.llm.model}")
        print(f"  Host: {voris.llm.host}:{voris.llm.port}\n")
    
    # Test 1: Built-in keyword commands (fast)
    print("-" * 70)
    print("TEST 1: Built-in Keyword Commands (Fast)")
    print("-" * 70)
    
    keyword_tests = [
        "help",
        "status",
    ]
    
    for cmd in keyword_tests:
        print(f"\n  Command: '{cmd}'")
        response = voris.process_text_command(cmd)
        print(f"  Response: {response[:100]}...")
    
    # Test 2: Natural language queries (uses LLM)
    print("\n\n" + "-" * 70)
    print("TEST 2: Natural Language Queries (LLM Fallback)")
    print("-" * 70)
    print("\nNote: First LLM query takes ~2-3 minutes to load model.")
    print("Subsequent queries are much faster (~2-5 seconds).\n")
    
    if voris.llm and voris.llm.is_available():
        nl_tests = [
            "Hello, how are you?",
            "What can you do?",
            "Tell me about Python",
        ]
        
        for i, query in enumerate(nl_tests, 1):
            print(f"\n  Query {i}: '{query}'")
            try:
                response = voris.process_text_command(query)
                if response and len(response) > 10:
                    print(f"  ✓ Response: {response[:120]}...")
                else:
                    print(f"  ⚠ Response (short): {response}")
            except Exception as e:
                print(f"  ✗ Error: {e}")
    else:
        print("  ⚠ LLM not available - skipping natural language tests")
    
    # Test 3: API Health Check
    print("\n\n" + "-" * 70)
    print("TEST 3: System Status")
    print("-" * 70)
    print()
    
    # Get system statistics
    stats = voris.get_statistics()
    print(f"  Version: {stats.get('voris_version', 'unknown')}")
    print(f"  Uptime: {stats.get('uptime', 'unknown')}")
    
    system_info = stats.get('system', {})
    if system_info:
        print(f"  Platform: {system_info.get('system', 'unknown')}")
        print(f"  Python: {system_info.get('python_version', 'unknown')}")
    
    perception = stats.get('perception', {})
    print(f"  Perception: {'Enabled' if perception.get('enabled') else 'Disabled'}")
    
    print("\n" + "="*70)
    print("Test Complete!")
    print("="*70 + "\n")
    
    # Shutdown
    voris.stop()
    print("VORIS shutdown complete.\n")

if __name__ == '__main__':
    try:
        test_voris_with_llm()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
