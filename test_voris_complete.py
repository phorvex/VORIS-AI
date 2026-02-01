#!/usr/bin/env python3
"""
Comprehensive VORIS System Test
Tests all components including LLM integration with VORIS personality
"""

import sys
import os
sys.path.insert(0, 'src')

import time
import logging
from voris_core import VORISCore

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

def separator(title):
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def test_result(test_name, passed, details=""):
    status = "✓ PASS" if passed else "✗ FAIL"
    print(f"{status}: {test_name}")
    if details:
        print(f"  Details: {details}")

def main():
    print("\n" + "="*70)
    print("  VORIS COMPREHENSIVE SYSTEM TEST")
    print("  Testing all components with LLM integration")
    print("="*70)
    
    passed_tests = 0
    total_tests = 0
    
    # Test 1: Initialize VORIS
    separator("TEST 1: VORIS Initialization")
    total_tests += 1
    try:
        voris = VORISCore()
        test_result("VORIS Core Initialization", True)
        passed_tests += 1
    except Exception as e:
        test_result("VORIS Core Initialization", False, str(e))
        return
    
    time.sleep(1)
    
    # Test 2: LLM Availability
    separator("TEST 2: LLM Engine Status")
    total_tests += 1
    if voris.llm and voris.llm.is_available():
        test_result("LLM Engine Available", True, f"Model: {voris.llm.model}")
        passed_tests += 1
    else:
        test_result("LLM Engine Available", False, "LLM not initialized or unavailable")
    
    # Test 3: Basic Commands
    separator("TEST 3: Basic System Commands")
    basic_commands = [
        ("status", "system status"),
        ("help", "help information"),
        ("stats", "system statistics"),
    ]
    
    for cmd, description in basic_commands:
        total_tests += 1
        try:
            response = voris.process_text_command(cmd)
            if response and len(response) > 10:
                test_result(f"Command '{cmd}'", True, response[:80] + "...")
                passed_tests += 1
            else:
                test_result(f"Command '{cmd}'", False, "Empty or invalid response")
        except Exception as e:
            test_result(f"Command '{cmd}'", False, str(e))
    
    # Test 4: VORIS Personality - Self-Identification
    separator("TEST 4: VORIS Personality - Self-Identification")
    identity_questions = [
        "What is your name?",
        "Who are you?",
        "Tell me about yourself",
        "Introduce yourself"
    ]
    
    for question in identity_questions:
        total_tests += 1
        try:
            response = voris.process_text_command(question)
            # Check if response mentions VORIS
            if response and "VORIS" in response.upper():
                test_result(f"Identity: '{question}'", True, response[:100] + "...")
                passed_tests += 1
            else:
                test_result(f"Identity: '{question}'", False, f"Response doesn't mention VORIS: {response[:100]}")
        except Exception as e:
            test_result(f"Identity: '{question}'", False, str(e))
    
    # Test 5: VORIS Knowledge and Capabilities
    separator("TEST 5: VORIS Capabilities")
    capability_tests = [
        ("What are your capabilities?", ["monitor", "system", "diagnostic", "calculation", "timeline"]),
        ("What can you do?", ["help", "assist", "monitor", "track"]),
    ]
    
    for question, keywords in capability_tests:
        total_tests += 1
        try:
            response = voris.process_text_command(question)
            # Check if response mentions at least one capability keyword
            mentioned = [kw for kw in keywords if kw.lower() in response.lower()]
            if response and len(mentioned) > 0:
                test_result(f"Capabilities: '{question}'", True, f"Mentioned: {', '.join(mentioned)}")
                passed_tests += 1
            else:
                test_result(f"Capabilities: '{question}'", False, f"No capabilities mentioned in: {response[:100]}")
        except Exception as e:
            test_result(f"Capabilities: '{question}'", False, str(e))
    
    # Test 6: General Knowledge
    separator("TEST 6: General Knowledge and Reasoning")
    knowledge_tests = [
        ("What is 25 times 4?", ["100"]),
        ("What is the capital of France?", ["Paris"]),
        ("Explain what an operating system does", ["program", "software", "hardware", "manage", "computer"]),
    ]
    
    for question, expected_keywords in knowledge_tests:
        total_tests += 1
        try:
            response = voris.process_text_command(question)
            # Check if response contains expected keywords
            found = [kw for kw in expected_keywords if kw.lower() in response.lower()]
            if response and len(found) > 0:
                test_result(f"Knowledge: '{question}'", True, f"Response: {response[:100]}...")
                passed_tests += 1
            else:
                test_result(f"Knowledge: '{question}'", False, f"Expected keywords not found: {response[:100]}")
        except Exception as e:
            test_result(f"Knowledge: '{question}'", False, str(e))
    
    # Test 7: Context and Conversation
    separator("TEST 7: Conversation Context")
    total_tests += 1
    try:
        # First message - set context
        response1 = voris.process_text_command("My name is Alice")
        time.sleep(0.5)
        
        # Second message - check if context is maintained
        response2 = voris.process_text_command("What is my name?")
        
        if response2 and "alice" in response2.lower():
            test_result("Context Retention", True, f"Correctly recalled name: {response2[:80]}")
            passed_tests += 1
        else:
            test_result("Context Retention", False, f"Failed to recall name: {response2[:80]}")
    except Exception as e:
        test_result("Context Retention", False, str(e))
    
    # Test 8: System Integration
    separator("TEST 8: System Integration")
    total_tests += 1
    try:
        # Ask about system status through natural language
        response = voris.process_text_command("How is the system performing?")
        if response and len(response) > 20:
            test_result("Natural Language System Query", True, response[:100] + "...")
            passed_tests += 1
        else:
            test_result("Natural Language System Query", False, "No meaningful response")
    except Exception as e:
        test_result("Natural Language System Query", False, str(e))
    
    # Test 9: Error Handling
    separator("TEST 9: Error Handling and Edge Cases")
    edge_cases = [
        ("", "empty command"),
        ("asdfghjkl qwerty", "gibberish"),
    ]
    
    for cmd, description in edge_cases:
        total_tests += 1
        try:
            response = voris.process_text_command(cmd)
            # Should handle gracefully without crashing
            test_result(f"Edge Case: {description}", True, "Handled gracefully")
            passed_tests += 1
        except Exception as e:
            test_result(f"Edge Case: {description}", False, f"Exception: {str(e)}")
    
    # Test 10: LLM Response Quality
    separator("TEST 10: LLM Response Quality")
    if voris.llm and voris.llm.is_available():
        total_tests += 1
        try:
            # Clear history for clean test
            voris.llm.clear_history()
            
            # Test direct LLM chat
            response = voris.llm.chat(
                "Hello! Please introduce yourself as VORIS and explain what you can do in 2-3 sentences.",
                system_context="You are VORIS. Be concise but informative."
            )
            
            if response and len(response) > 50 and "VORIS" in response.upper():
                test_result("LLM Response Quality", True, f"Response: {response[:150]}...")
                passed_tests += 1
            else:
                test_result("LLM Response Quality", False, f"Poor quality response: {response[:100]}")
        except Exception as e:
            test_result("LLM Response Quality", False, str(e))
    else:
        print("  Skipping LLM quality test (LLM not available)")
    
    # Final Summary
    separator("TEST SUMMARY")
    print(f"\nTotal Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")
    print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
    
    if passed_tests == total_tests:
        print("\n✓ ALL TESTS PASSED! VORIS is functioning perfectly.")
        return 0
    elif passed_tests >= total_tests * 0.8:
        print("\n⚠ Most tests passed. System is functional with minor issues.")
        return 0
    else:
        print("\n✗ Significant issues detected. Review failed tests.")
        return 1

if __name__ == "__main__":
    exit(main())
