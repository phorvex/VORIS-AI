#!/usr/bin/env python3
"""
VORIS - Versatile Offline Responsive Intelligence System
Main entry point and command-line interface.
"""

import os
import sys
import argparse
import logging

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from voris_core import VORISCore
from utils import setup_logging, get_voris_root, check_dependencies


def main():
    """Main entry point for VORIS."""
    
    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description='VORIS - Versatile Offline Responsive Intelligence System',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  voris.py                    Start VORIS in interactive mode
  voris.py --status           Show system status
  voris.py --diagnose         Run system diagnostics
  voris.py --calculate "2+2"  Perform calculation
  voris.py --check-deps       Check dependencies
        '''
    )
    
    parser.add_argument(
        '--version',
        action='store_true',
        help='Show VORIS version and exit'
    )
    
    parser.add_argument(
        '--status',
        action='store_true',
        help='Show system status and exit'
    )
    
    parser.add_argument(
        '--diagnose',
        action='store_true',
        help='Run system diagnostics and exit'
    )
    
    parser.add_argument(
        '--calculate',
        type=str,
        metavar='EXPRESSION',
        help='Perform calculation and exit'
    )
    
    parser.add_argument(
        '--timeline',
        action='store_true',
        help='Show recent timeline events'
    )
    
    parser.add_argument(
        '--check-deps',
        action='store_true',
        help='Check system dependencies'
    )
    
    parser.add_argument(
        '--log-level',
        type=str,
        default='INFO',
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'],
        help='Set logging level (default: INFO)'
    )
    
    parser.add_argument(
        '--no-voice',
        action='store_true',
        help='Disable voice interface'
    )
    
    parser.add_argument(
        '--config',
        type=str,
        metavar='PATH',
        help='Path to configuration file'
    )
    
    args = parser.parse_args()
    
    # Setup logging
    log_file = os.path.join(get_voris_root(), 'logs', 'voris.log')
    setup_logging(args.log_level, log_file)
    
    logger = logging.getLogger(__name__)
    
    try:
        # Handle version
        if args.version:
            print(f"VORIS v{VORISCore.VERSION}")
            return 0
        
        # Handle dependency check
        if args.check_deps:
            print("Checking dependencies...\n")
            deps = check_dependencies()
            
            required = ['psutil', 'yaml']
            optional = ['numpy', 'scipy', 'sympy', 'vosk', 'pyttsx3', 'sounddevice']
            
            print("Required dependencies:")
            for dep in required:
                status = "✓ Installed" if deps.get(dep, False) else "✗ Missing"
                print(f"  {dep:15} {status}")
            
            print("\nOptional dependencies:")
            for dep in optional:
                status = "✓ Installed" if deps.get(dep, False) else "✗ Missing"
                print(f"  {dep:15} {status}")
            
            missing_required = [d for d in required if not deps.get(d, False)]
            if missing_required:
                print(f"\n⚠ Missing required dependencies: {', '.join(missing_required)}")
                print("Install with: pip install -r requirements.txt")
                return 1
            
            return 0
        
        # Initialize VORIS
        logger.info("Starting VORIS...")
        voris = VORISCore()
        voris.start()
        
        # Handle quick commands
        if args.status:
            response = voris.process_text_command('status')
            print(f"\n{response}\n")
            voris.stop()
            return 0
        
        if args.diagnose:
            response = voris.process_text_command('diagnose')
            print(f"\n{response}\n")
            voris.stop()
            return 0
        
        if args.calculate:
            response = voris.process_text_command(f'calculate {args.calculate}')
            print(f"\n{response}\n")
            voris.stop()
            return 0
        
        if args.timeline:
            response = voris.process_text_command('timeline')
            print(f"\n{response}\n")
            voris.stop()
            return 0
        
        # Disable voice if requested
        if args.no_voice:
            voris.voice.stop()
            logger.info("Voice interface disabled")
        
        # Run interactive mode
        voris.run_interactive()
        
        return 0
    
    except KeyboardInterrupt:
        print("\n\nShutdown requested...")
        return 0
    
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        print(f"\nFatal error: {e}")
        return 1


if __name__ == '__main__':
    sys.exit(main())
