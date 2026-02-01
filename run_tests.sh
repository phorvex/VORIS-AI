#!/bin/bash
# Comprehensive test runner for VORIS

echo "=========================================="
echo "  VORIS COMPREHENSIVE TEST SUITE"
echo "=========================================="
echo ""

FAILED=0
PASSED=0

# Function to run test and track results
run_test() {
    local name="$1"
    local command="$2"
    
    echo "Running: $name"
    echo "----------------------------------------"
    
    if eval "$command"; then
        echo "✓ $name PASSED"
        ((PASSED++))
    else
        echo "✗ $name FAILED"
        ((FAILED++))
    fi
    echo ""
}

# Run all tests
run_test "System Tests" "python3 test_system.py > /dev/null 2>&1"
run_test "Perception Tests" "python3 test_perception.py > /dev/null 2>&1"
run_test "API Tests" "timeout 40 python3 test_api.py > /dev/null 2>&1"
run_test "Integration Tests" "timeout 40 python3 test_integration.py > /dev/null 2>&1"

# Summary
echo "=========================================="
echo "  TEST SUMMARY"
echo "=========================================="
echo "Passed: $PASSED"
echo "Failed: $FAILED"
echo ""

if [ $FAILED -eq 0 ]; then
    echo "✓✓✓ ALL TESTS PASSED ✓✓✓"
    echo ""
    echo "VORIS is fully operational!"
    echo ""
    echo "Next steps:"
    echo "  1. Start VORIS: python3 voris.py"
    echo "  2. Access API: http://localhost:8080/docs"
    echo "  3. Read docs: cat START_HERE.md"
    exit 0
else
    echo "✗✗✗ SOME TESTS FAILED ✗✗✗"
    echo ""
    echo "Please review the test output above."
    exit 1
fi
