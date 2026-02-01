#!/usr/bin/env python3
"""
Test script for LLM integration with VORIS.
Tests Dolphin-Mixtral responses and natural language understanding.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from llm_engine import LLMEngine
import time

def test_llm_connection():
    """Test that LLM can connect to Ollama."""
    print("\n" + "="*60)
    print("TEST 1: LLM Connection")
    print("="*60)
    
    llm = LLMEngine(model='dolphin-mixtral', host='localhost', port=11434)
    
    if llm.is_available():
        print("✓ LLM connection successful")
        print(f"  Model: {llm.model}")
        print(f"  Host: {llm.host}:{llm.port}")
        return True
    else:
        print("✗ LLM connection failed")
        return False


def test_basic_generation():
    """Test basic text generation."""
    print("\n" + "="*60)
    print("TEST 2: Basic Text Generation")
    print("="*60)
    
    llm = LLMEngine(model='dolphin-mixtral', host='localhost', port=11434)
    
    prompt = "What is the capital of France?"
    print(f"Prompt: {prompt}")
    
    response = llm.generate(prompt)
    if response:
        print(f"✓ Generation successful")
        print(f"Response: {response[:200]}...")
        return True
    else:
        print("✗ Generation failed")
        return False


def test_command_understanding():
    """Test command understanding via LLM."""
    print("\n" + "="*60)
    print("TEST 3: Command Understanding")
    print("="*60)
    
    llm = LLMEngine(model='dolphin-mixtral', host='localhost', port=11434)
    
    test_commands = [
        "What's the weather like?",
        "Can you help me understand Python?",
        "Tell me a joke",
        "Explain quantum mechanics"
    ]
    
    for cmd in test_commands:
        print(f"\nCommand: {cmd}")
        result = llm.understand_command(cmd)
        if result:
            print(f"✓ Understood as: {result.get('intent', 'unknown')}")
            if 'confidence' in result:
                print(f"  Confidence: {result['confidence']:.2f}")
        else:
            print("✗ Could not understand command")
    
    return True


def test_conversation_history():
    """Test conversation context tracking."""
    print("\n" + "="*60)
    print("TEST 4: Conversation History")
    print("="*60)
    
    llm = LLMEngine(model='dolphin-mixtral', host='localhost', port=11434)
    
    system_context = "You are VORIS, a helpful AI assistant."
    
    # First message
    msg1 = "My name is Alice"
    print(f"\nUser: {msg1}")
    resp1 = llm.chat(msg1, system_context=system_context)
    print(f"VORIS: {resp1[:100]}...")
    
    # Second message (should remember the name)
    msg2 = "What's my name?"
    print(f"\nUser: {msg2}")
    resp2 = llm.chat(msg2, system_context=system_context)
    print(f"VORIS: {resp2[:100]}...")
    
    # Check history
    history_len = len(llm.conversation_history)
    print(f"\n✓ Conversation history maintained: {history_len} messages")
    return True


def test_voris_integration():
    """Test VORIS core integration with LLM."""
    print("\n" + "="*60)
    print("TEST 5: VORIS Core Integration")
    print("="*60)
    
    try:
        from voris_core import VORISCore
        
        # Initialize VORIS
        print("Initializing VORIS with LLM...")
        voris = VORISCore()
        
        if hasattr(voris, 'llm') and voris.llm:
            print("✓ VORIS LLM initialized")
            print(f"  LLM available: {voris.llm.is_available()}")
            
            # Test a natural language command
            test_query = "Tell me about yourself"
            print(f"\nTest query: {test_query}")
            response = voris.process_text_command(test_query)
            print(f"Response: {response[:200]}...")
            return True
        else:
            print("✗ VORIS LLM not initialized")
            return False
    
    except Exception as e:
        print(f"✗ VORIS integration test failed: {e}")
        return False


def run_all_tests():
    """Run all LLM integration tests."""
    print("\n" + "="*60)
    print("VORIS LLM Integration Test Suite")
    print("Testing Dolphin-Mixtral via Ollama")
    print("="*60)
    
    tests = [
        ("Connection", test_llm_connection),
        ("Basic Generation", test_basic_generation),
        ("Command Understanding", test_command_understanding),
        ("Conversation History", test_conversation_history),
        ("VORIS Integration", test_voris_integration),
    ]
    
    results = {}
    for name, test_func in tests:
        try:
            results[name] = test_func()
            time.sleep(1)  # Brief pause between tests
        except Exception as e:
            print(f"\n✗ Test '{name}' raised exception: {e}")
            results[name] = False
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for name, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status}: {name}")
    
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    print(f"\nTotal: {passed}/{total} tests passed")
    print("="*60 + "\n")
    
    return all(results.values())


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)
