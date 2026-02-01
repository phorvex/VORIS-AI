#!/usr/bin/env python3
"""
Simple LLM integration test for VORIS with Neural-Chat via Ollama.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from llm_engine import LLMEngine
import time

print("\n" + "="*60)
print("VORIS LLM Integration - Simple Test")
print("="*60 + "\n")

# Test 1: Connection
print("TEST 1: LLM Connection")
print("-" * 40)
llm = LLMEngine(model='neural-chat', host='localhost', port=11434)
print(f"Available: {llm.is_available()}")
print(f"Model: {llm.model}")
print()

# Test 2: Generate response
print("TEST 2: Generate Response")
print("-" * 40)
if llm.is_available():
    response = llm.generate("What is Python?")
    print(f"Response: {response[:150]}...")
    print(f"Length: {len(response)} chars")
else:
    print("LLM not available")
print()

# Test 3: Chat mode
print("TEST 3: Chat Mode")
print("-" * 40)
if llm.is_available():
    msg1 = llm.generate("My favorite color is blue", system_context="You are a helpful assistant.")
    print(f"Message 1: {msg1[:100]}...")
    
    msg2 = llm.generate("What's my favorite color?", system_context="You are a helpful assistant.")
    print(f"Message 2: {msg2[:100]}...")
else:
    print("LLM not available")
print()

# Test 4: VORIS Integration
print("TEST 4: VORIS Core Integration")
print("-" * 40)
try:
    from voris_core import VORISCore
    voris = VORISCore()
    
    if hasattr(voris, 'llm') and voris.llm:
        print(f"VORIS LLM Status: {voris.llm.is_available()}")
        print(f"Model: {voris.llm.model}")
        
        # Test natural language command
        response = voris.process_text_command("Hello VORIS!")
        print(f"VORIS Response: {response[:100]}...")
    else:
        print("LLM not initialized in VORIS")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
print("Test Complete")
print("="*60 + "\n")
