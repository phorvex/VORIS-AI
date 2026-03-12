"""
VORIS - Core System
Central orchestration and control system for VORIS AI.
"""

import os
import sys
import logging
import time
from datetime import datetime
from typing import Dict, Any, Optional
from pathlib import Path

# Add src directory to path
sys.path.insert(0, os.path.dirname(__file__))

from system_monitor import SystemMonitor
from timeline_manager import TimelineManager
from troubleshooting_engine import TroubleshootingEngine
from voice_interface import VoiceInterface, VoiceCommandHandler
from perception_engine import PerceptionEngine
from camera_capture import CameraCapture
from media_player import MediaPlayer
from api_server import APIServer
from llm_engine import LLMEngine
from utils import load_config
from calculation_engine import CalculationEngine
from self_repair import SelfRepair

# Ensure logs directory exists before configuring the file handler
_logs_dir = os.path.join(os.path.dirname(__file__), '..', 'logs')
os.makedirs(_logs_dir, exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(_logs_dir, 'voris.log')),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class VORISCore:
    """
    VORIS (Versatile Offline Responsive Intelligence System)
    Central control system that orchestrates all modules.
    """
    
    VERSION = "1.0.0"
    
    def __init__(self, root_dir: Optional[str] = None):
        """
        Initialize VORIS core system.
        
        Args:
            root_dir: Root directory of VORIS installation
        """
        if root_dir is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        self.root_dir = root_dir
        self.is_running = False
        self.start_time = None
        self.config = load_config(os.path.join(self.root_dir, 'config', 'config.yaml'))
        
        # Ensure required directories exist
        self._ensure_directories()
        
        logger.info(f"Initializing VORIS v{self.VERSION}")
        
        # Initialize modules
        try:
            self.timeline = TimelineManager()
            self.system_monitor = SystemMonitor(poll_interval=5)
            self.troubleshooter = TroubleshootingEngine(self.system_monitor, self.timeline)
            self.calculator = CalculationEngine()
            self.self_repair = SelfRepair(self.root_dir)
            self.voice = VoiceInterface(
                wake_word="voris",
                command_callback=self._handle_voice_command,
                audio_frame_callback=self._handle_audio_frame
            )

            # Initialize perception engine (face/voice/body/patterns)
            features = self.config.get('features', {})
            perception_config = self.config.get('perception', {})
            if features.get('perception', True) and perception_config.get('enabled', True):
                self.perception = PerceptionEngine(
                    config=perception_config,
                    event_callback=self._handle_perception_event
                )
            else:
                self.perception = None

            camera_config = self.config.get('camera', {})
            if self.perception and camera_config.get('enabled', True):
                self.camera = CameraCapture(
                    device_index=int(camera_config.get('device_index', 0)),
                    fps=int(camera_config.get('fps', 10)),
                    width=camera_config.get('width'),
                    height=camera_config.get('height'),
                    frame_callback=self._handle_camera_frame,
                    source_name=camera_config.get('source_name')
                )
            else:
                self.camera = None

            media_config = self.config.get('media', {})
            self.media = MediaPlayer(media_config)

            api_config = self.config.get('api_server', {})
            self.api_server = APIServer(
                core=self,
                host=api_config.get('host', '0.0.0.0'),
                port=int(api_config.get('port', 8080)),
                enabled=api_config.get('enabled', True)
            )

            # Initialize LLM Engine (Neural-Chat via Ollama)
            llm_config = self.config.get('llm', {})
            if llm_config.get('enabled', True):
                self.llm = LLMEngine(
                    model=llm_config.get('model', 'neural-chat'),
                    host=llm_config.get('host', 'localhost'),
                    port=int(llm_config.get('port', 11434)),
                    timeout_seconds=int(llm_config.get('timeout_seconds', 120)),
                    max_tokens=int(llm_config.get('max_tokens', 150))
                )
                logger.info(f"LLM Engine initialized: {self.llm.model if self.llm.enabled else 'disabled'}")
            else:
                self.llm = None
            
            # Log initialization
            self.timeline.add_event(
                event_type='system_start',
                category='system',
                description='VORIS system initialized',
                severity='info'
            )
            
            logger.info("All modules initialized successfully")
        
        except Exception as e:
            logger.error(f"Failed to initialize VORIS: {e}")
            raise
    
    def _ensure_directories(self):
        """Ensure required directories exist."""
        dirs = ['data', 'logs', 'backups', 'config']
        for dir_name in dirs:
            dir_path = os.path.join(self.root_dir, dir_name)
            os.makedirs(dir_path, exist_ok=True)
    
    def start(self):
        """Start VORIS system."""
        if self.is_running:
            logger.warning("VORIS is already running")
            return
        
        self.is_running = True
        self.start_time = datetime.now()
        
        logger.info("Starting VORIS system...")
        
        # Start system monitoring
        self.system_monitor.start_monitoring()
        
        # Skip initial diagnostics for faster startup
        # Run initial diagnostics
        # logger.info("Running initial diagnostics...")
        # initial_check = self.troubleshooter.run_diagnostics()
        # if initial_check:
        #     logger.warning(f"Detected {len(initial_check)} issues during startup")
        
        # Start voice interface
        self.voice.start()

        # Start perception engine
        if self.perception:
            self.perception.start()

        # Start camera capture
        if self.camera:
            self.camera.start()

        # Start API server
        if self.api_server:
            self.api_server.start()
        
        # Log start event
        self.timeline.add_event(
            event_type='system_start',
            category='system',
            description='VORIS fully operational',
            severity='info'
        )
        
        logger.info("VORIS is now fully operational")
        self._print_welcome()
    
    def stop(self):
        """Stop VORIS system."""
        if not self.is_running:
            return
        
        logger.info("Shutting down VORIS...")
        
        # Stop voice interface
        self.voice.stop()

        # Stop perception engine
        if self.perception:
            self.perception.stop()

        # Stop camera capture
        if self.camera:
            self.camera.stop()

        # Stop API server
        if self.api_server:
            self.api_server.stop()
        
        # Stop system monitoring
        self.system_monitor.stop_monitoring()
        
        # Log shutdown event
        uptime = datetime.now() - self.start_time
        self.timeline.add_event(
            event_type='system_stop',
            category='system',
            description=f'VORIS shutdown after {uptime}',
            severity='info'
        )
        
        self.is_running = False
        logger.info("VORIS shutdown complete")
    
    def _print_welcome(self):
        """Print welcome message."""
        print("\n" + "="*60)
        print("  VORIS - Versatile Offline Responsive Intelligence System")
        print(f"  Version {self.VERSION}")
        print("="*60)
        print("\nVORIS is now online and ready to assist.")
        print("Say 'VORIS' followed by your command, or type 'help' for options.")
        print("\nAvailable commands:")
        print("  - status      : Show system status")
        print("  - diagnose    : Run system diagnostics")
        print("  - timeline    : Show recent events")
        print("  - calculate   : Perform calculation")
        print("  - help        : Show detailed help")
        print("  - exit        : Shutdown VORIS")
        print("\n")
    
    def _handle_voice_command(self, command: str, intent: str, entities: Dict[str, Any]) -> str:
        """
        Handle voice commands from the voice interface.
        
        Args:
            command: Original command text
            intent: Parsed intent
            entities: Extracted entities
        
        Returns:
            Response text
        """
        logger.info(f"Processing command: {intent}")
        
        start_time = time.time()
        
        try:
            # Route to appropriate handler
            if intent == 'query_system_status':
                response = self._cmd_status()
            elif intent == 'query_timeline':
                response = self._cmd_timeline(entities)
            elif intent == 'action_calculate':
                response = self._cmd_calculate(entities)
            elif intent == 'action_troubleshoot':
                response = self._cmd_troubleshoot()
            elif intent == 'query_time':
                now = datetime.now()
                response = f"The current time is {now.strftime('%I:%M %p')} on {now.strftime('%A, %B %d, %Y')}."
            elif intent == 'action_rollback':
                response = "Rollback functionality requires confirmation. Please specify the target date or backup ID."
            elif intent == 'control_help':
                response = self._cmd_help()
            else:
                response = "I understand your request, but I'm not sure how to help with that specific task yet."
            
            # Log command
            execution_time = int((time.time() - start_time) * 1000)
            self.timeline.log_voice_command(
                command_text=command,
                intent=intent,
                entities=entities,
                response=response,
                success=True,
                execution_time_ms=execution_time
            )
            
            return response
        
        except Exception as e:
            logger.error(f"Error handling command: {e}")
            return "I encountered an error processing that request. Please try again."

    def _handle_perception_event(self, event: Dict[str, Any]):
        """
        Handle perception events and log to timeline.

        Args:
            event: Perception event payload
        """
        try:
            event_type = event.get('event_type', 'perception_event')
            summary = event.get('summary', 'Perception event')
            severity = event.get('severity', 'info')

            self.timeline.add_event(
                event_type=event_type,
                category='perception',
                description=summary,
                details=event,
                severity=severity
            )
        except Exception as e:
            logger.debug(f"Failed to log perception event: {e}")

    def _handle_audio_frame(self, audio: Any, sample_rate: int):
        """Forward audio frames to perception engine for speaker recognition."""
        if self.perception:
            self.perception.submit_audio(audio, sample_rate, source="microphone")

    def _handle_camera_frame(self, frame_bgr: Any, source: str):
        """Forward camera frames to perception engine for visual analysis."""
        if self.perception:
            self.perception.submit_frame(frame_bgr, source=source)
    
    def _cmd_status(self) -> str:
        """Get system status."""
        status = self.system_monitor.get_status_summary()
        
        # Format response
        cpu = status['cpu']['usage_percent']
        memory = status['memory']['used_percent']
        
        # Get disk status for main partition
        disk_info = status['disk']['partitions'][0] if status['disk']['partitions'] else None
        disk_percent = disk_info['percent'] if disk_info else 0
        
        # Check alerts
        alerts = status['alerts']
        alert_msg = ""
        if alerts:
            alert_msg = f" However, I've detected {len(alerts)} alerts that need attention."
        
        return (
            f"All systems are operating {'optimally' if not alerts else 'with some issues'}. "
            f"CPU usage is at {cpu:.0f} percent, "
            f"memory at {memory:.0f} percent, "
            f"and disk space at {disk_percent:.0f} percent capacity.{alert_msg}"
        )
    
    def _cmd_timeline(self, entities: Dict[str, Any]) -> str:
        """Query timeline."""
        time_ref = entities.get('time_reference', 'today')
        
        # Map time references to actual dates
        if time_ref == 'yesterday':
            from datetime import timedelta
            since = datetime.now() - timedelta(days=1)
        elif time_ref == 'last_week':
            from datetime import timedelta
            since = datetime.now() - timedelta(weeks=1)
        elif time_ref == 'last_month':
            from datetime import timedelta
            since = datetime.now() - timedelta(days=30)
        else:
            from datetime import timedelta
            since = datetime.now() - timedelta(days=1)
        
        events = self.timeline.get_recent_events(limit=10, since=since)
        
        if not events:
            return f"No significant events found for {time_ref}."
        
        # Count event types
        event_types = {}
        for event in events:
            event_type = event['event_type']
            event_types[event_type] = event_types.get(event_type, 0) + 1
        
        # Format response
        response = f"In the {time_ref} period, I recorded {len(events)} events. "
        
        highlights = []
        if 'package_install' in event_types:
            highlights.append(f"{event_types['package_install']} package installations")
        if 'package_remove' in event_types:
            highlights.append(f"{event_types['package_remove']} package removals")
        if 'error' in event_types:
            highlights.append(f"{event_types['error']} errors")
        
        if highlights:
            response += "This includes " + ", ".join(highlights) + "."
        
        return response
    
    def _cmd_calculate(self, entities: Dict[str, Any]) -> str:
        """Perform calculation."""
        expression = entities.get('expression', '')
        
        if not expression:
            return "Please specify what you'd like me to calculate."
        
        result = self.calculator.calculate(expression)
        
        if result['success']:
            # Log calculation
            self.timeline.log_calculation(
                expression=expression,
                result=str(result['result']),
                calculation_type=result['type'],
                execution_time_ms=result['execution_time_ms']
            )
            
            return f"The result is {result['result']}."
        else:
            return f"I couldn't calculate that. {result.get('error', 'Unknown error')}"
    
    def _cmd_troubleshoot(self) -> str:
        """Run troubleshooting."""
        results = self.troubleshooter.auto_troubleshoot()
        
        total = results['total_issues']
        resolved = results['resolved']
        unresolved = results['unresolved']
        
        if total == 0:
            return "System diagnostics complete. No issues detected."
        
        response = f"I found {total} issue{'s' if total != 1 else ''}. "
        
        if resolved > 0:
            response += f"I was able to automatically resolve {resolved} of them. "
        
        if unresolved > 0:
            response += f"{unresolved} issue{'s' if unresolved != 1 else ''} require{'s' if unresolved == 1 else ''} manual attention."
        
        return response
    
    def _cmd_help(self) -> str:
        """Show help information."""
        return (
            "I am VORIS, your versatile offline assistant. "
            "I can help you with system monitoring, troubleshooting, calculations, "
            "timeline queries, and various system management tasks. "
            "You can ask me about system status, run diagnostics, perform complex "
            "calculations, or query historical events. "
            "Just say my name followed by your request."
        )
    
    def process_text_command(self, command: str) -> str:
        """
        Process a text command (for CLI interface).
        
        Args:
            command: Command text
        
        Returns:
            Response text
        """
        command_lower = command.lower().strip()
        
        # Built-in commands
        if command_lower in ['exit', 'quit', 'shutdown']:
            self.stop()
            return "Shutting down VORIS..."
        
        elif command_lower in ['status', 'system status']:
            return self._cmd_status()
        
        elif command_lower in ['diagnose', 'troubleshoot', 'check']:
            return self._cmd_troubleshoot()
        
        elif command_lower in ['timeline', 'history', 'events']:
            return self._cmd_timeline({})
        
        elif command_lower.startswith('calculate '):
            expression = command[10:].strip()
            return self._cmd_calculate({'expression': expression})
        
        elif command_lower in ['help', '?']:
            return self._cmd_help()
        
        elif command_lower == 'stats':
            stats = self.get_statistics()
            return f"System Statistics:\n{self._format_stats(stats)}"

        elif command_lower.startswith('play '):
            source = command[5:].strip()
            if not self.media or not self.media.enabled:
                return "Media playback is not enabled."
            if not self.media.is_valid_source(source):
                return "That media source is not valid. Please provide a valid file path or URL."
            return "Playing media." if self.media.play(source) else "I couldn't start playback."

        elif command_lower in ['pause', 'pause media']:
            if not self.media:
                return "Media playback is not enabled."
            return "Paused." if self.media.pause() else "Pause is unavailable."

        elif command_lower in ['stop', 'stop media']:
            if not self.media:
                return "Media playback is not enabled."
            return "Stopped." if self.media.stop() else "Stop is unavailable."
        
        else:
            # Use LLM for natural language understanding if available
            if self.llm and self.llm.is_available():
                system_context = f"""You are VORIS (Versatile Offline Resource and Intelligence System), an advanced AI assistant.

Current system status: {self._get_quick_status()}

You are running on this user's local machine with full access to:
- System monitoring and diagnostics
- Timeline tracking and event logging
- Complex calculations and data analysis
- Voice interaction capabilities
- Media playback control
- Troubleshooting and self-repair functions

You can help with any question or task without limitations. Always:
- Be helpful, accurate, and comprehensive
- Identify yourself as VORIS when asked
- Provide detailed explanations when appropriate
- Admit uncertainty rather than guessing"""
                
                response = self.llm.chat(command, system_context=system_context)
                if response:
                    return response
            
            # Fall back to voice interface for basic processing
            return self.voice.process_text_command(command)
    
    def _get_quick_status(self) -> str:
        """Get a quick summary of system status for LLM context."""
        cpu_metrics = self.system_monitor.get_cpu_metrics()
        memory_metrics = self.system_monitor.get_memory_metrics()
        disk_metrics = self.system_monitor.get_disk_metrics()
        
        cpu_percent = cpu_metrics.get('percent', 0)
        memory_percent = (memory_metrics.get('used', 0) / memory_metrics.get('total', 1)) * 100
        disk_percent = (disk_metrics.get('used', 0) / disk_metrics.get('total', 1)) * 100
        
        return f"CPU: {cpu_percent:.1f}%, Memory: {memory_percent:.1f}%, Disk: {disk_percent:.1f}%"
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get comprehensive system statistics."""
        return {
            'voris_version': self.VERSION,
            'uptime': str(datetime.now() - self.start_time) if self.start_time else 'N/A',
            'system': self.system_monitor.get_system_info(),
            'timeline': self.timeline.get_statistics(),
            'voice': self.voice.get_statistics(),
            'calculation_history': len(self.calculator.history),
            'perception': self.perception.get_statistics() if self.perception else {'enabled': False},
            'media': self.media.status() if self.media else {'enabled': False},
            'api_server': {
                'enabled': bool(self.api_server)
            }
        }
    
    def _format_stats(self, stats: Dict[str, Any]) -> str:
        """Format statistics for display."""
        lines = []
        lines.append(f"  Version: {stats['voris_version']}")
        lines.append(f"  Uptime: {stats['uptime']}")
        lines.append(f"  Total Events: {stats['timeline']['total_events']}")
        lines.append(f"  Voice Commands: {stats['voice']['commands_processed']}")
        lines.append(f"  Calculations: {stats['calculation_history']}")
        return "\n".join(lines)
    
    def run_interactive(self):
        """Run VORIS in interactive CLI mode."""
        try:
            while self.is_running:
                try:
                    user_input = input("\n> ").strip()
                    
                    if not user_input:
                        continue
                    
                    response = self.process_text_command(user_input)
                    print(f"\nVORIS: {response}")
                
                except KeyboardInterrupt:
                    print("\n\nReceived interrupt signal...")
                    self.stop()
                    break
                except EOFError:
                    self.stop()
                    break
                except Exception as e:
                    logger.error(f"Error in interactive mode: {e}")
                    print(f"\nError: {e}")
        
        finally:
            if self.is_running:
                self.stop()
    
    def create_system_snapshot(self) -> str:
        """Create a complete system snapshot."""
        logger.info("Creating system snapshot...")
        
        # Gather system data
        packages = self.system_monitor.get_installed_packages()
        status = self.system_monitor.get_status_summary()
        
        snapshot_id = self.timeline.create_snapshot(
            packages=packages,
            metrics=status,
            disk_usage=status['disk'],
            process_list=status['top_processes']
        )
        
        logger.info(f"System snapshot created: {snapshot_id}")
        return snapshot_id


def main():
    """Main entry point."""
    try:
        # Initialize VORIS
        voris = VORISCore()
        
        # Start system
        voris.start()
        
        # Run interactive mode
        voris.run_interactive()
    
    except KeyboardInterrupt:
        print("\nShutdown requested...")
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"Fatal error: {e}")
        return 1
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
