#!/bin/bash

# VORIS UI - Validation & Quick Fix Script
# Runs automated tests and fixes common issues

set -e

echo "========================================="
echo "VORIS UI - Validation & Testing"
echo "========================================="
echo ""

# Check if we're in the right directory
if [ ! -f "pubspec.yaml" ]; then
    echo "❌ Error: Must run from voris_ui directory"
    echo "Run: cd voris_ui && ./validate.sh"
    exit 1
fi

echo "✓ In correct directory"
echo ""

# Check for Flutter
echo "Checking Flutter installation..."
if ! command -v flutter &> /dev/null; then
    echo "⚠️  Flutter not found!"
    echo ""
    echo "Install Flutter from: https://docs.flutter.dev/get-started/install"
    echo ""
    echo "Quick install for Linux:"
    echo "  snap install flutter --classic"
    echo ""
    echo "After installing, run this script again."
    exit 1
fi

echo "✓ Flutter found: $(flutter --version | head -n 1)"
echo ""

# Run Flutter doctor
echo "Running Flutter doctor..."
flutter doctor
echo ""

# Get dependencies
echo "Installing dependencies..."
flutter pub get
echo ""

# Analyze code
echo "Analyzing code..."
if flutter analyze; then
    echo "✓ Code analysis passed!"
else
    echo "⚠️  Code analysis found issues"
fi
echo ""

# Check formatting
echo "Checking code formatting..."
if flutter format --dry-run . | grep -q "Formatted"; then
    echo "ℹ️  Some files need formatting"
    read -p "Auto-format? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        flutter format .
        echo "✓ Code formatted"
    fi
else
    echo "✓ Code is properly formatted"
fi
echo ""

# Run tests (if any exist)
if [ -d "test" ] && [ "$(ls -A test)" ]; then
    echo "Running tests..."
    flutter test
    echo ""
fi

# Platform checks
echo "Platform Availability:"
flutter devices | grep -q "Linux" && echo "  ✓ Linux available" || echo "  ⨯ Linux not available"
flutter devices | grep -q "Chrome" && echo "  ✓ Web available" || echo "  ⨯ Web not available"
echo ""

# Summary
echo "========================================="
echo "Validation Complete!"
echo "========================================="
echo ""
echo "The VORIS UI code is ready to run!"
echo ""
echo "Quick start:"
echo "  flutter run -d linux    # Run on Linux"
echo "  flutter run -d chrome   # Run on Web"
echo "  flutter build apk       # Build for Android"
echo ""
echo "Connect VORIS backend:"
echo "  1. Start VORIS: cd .. && python3 voris.py"
echo "  2. In app Settings, set Server URL"
echo "  3. Default: http://localhost:8080"
echo ""
