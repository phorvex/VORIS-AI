#!/bin/bash

# VORIS UI - Quick Setup Script
# Automatically sets up Flutter and dependencies

set -e

echo "========================================="
echo "VORIS UI - Quick Setup"
echo "========================================="
echo ""

# Check if Flutter is installed
if ! command -v flutter &> /dev/null; then
    echo "❌ Flutter is not installed!"
    echo "Please install Flutter first: https://docs.flutter.dev/get-started/install"
    exit 1
fi

echo "✅ Flutter found: $(flutter --version | head -n 1)"
echo ""

# Check Flutter doctor
echo "Running Flutter doctor..."
flutter doctor
echo ""

# Get dependencies
echo "Installing dependencies..."
flutter pub get
echo ""

# Platform-specific setup
echo "Platform-specific setup:"
echo ""

# Linux
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Detected Linux"
    
    # Check for GTK
    if ! pkg-config --exists gtk+-3.0; then
        echo "⚠️  GTK+ 3.0 not found. Installing..."
        
        if command -v apt-get &> /dev/null; then
            sudo apt-get update
            sudo apt-get install -y clang cmake ninja-build pkg-config libgtk-3-dev liblzma-dev
        elif command -v dnf &> /dev/null; then
            sudo dnf install -y clang cmake ninja-build pkg-config gtk3-devel
        elif command -v pacman &> /dev/null; then
            sudo pacman -S --noconfirm clang cmake ninja pkg-config gtk3
        else
            echo "❌ Unable to auto-install dependencies. Please install manually."
        fi
    else
        echo "✅ GTK+ 3.0 found"
    fi
    
    flutter config --enable-linux-desktop
    echo "✅ Linux desktop enabled"

# macOS
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "Detected macOS"
    
    # Check for CocoaPods
    if ! command -v pod &> /dev/null; then
        echo "⚠️  CocoaPods not found. Installing..."
        sudo gem install cocoapods
    else
        echo "✅ CocoaPods found"
    fi
    
    # Setup iOS pods
    if [ -d "ios" ]; then
        echo "Installing iOS dependencies..."
        cd ios
        pod install
        cd ..
        echo "✅ iOS dependencies installed"
    fi
    
    flutter config --enable-macos-desktop

# Windows (Git Bash or WSL)
elif [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
    echo "Detected Windows"
    flutter config --enable-windows-desktop
    echo "⚠️  Make sure Visual Studio 2022 with C++ tools is installed"
fi

echo ""
echo "========================================="
echo "✅ Setup Complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Start VORIS backend: cd .. && ./start_voris.sh"
echo "2. Run VORIS UI:"
echo "   - Linux:   flutter run -d linux"
echo "   - Windows: flutter run -d windows"
echo "   - Android: flutter run -d android"
echo "   - iOS:     flutter run -d ios"
echo ""
echo "For detailed instructions, see SETUP_GUIDE.md"
echo ""
