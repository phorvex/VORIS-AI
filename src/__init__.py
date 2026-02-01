"""
VORIS Source Package
"""

__version__ = "1.0.0"
__author__ = "VORIS Development Team"
__description__ = "Versatile Offline Responsive Intelligence System"

from .voris_core import VORISCore
from .system_monitor import SystemMonitor
from .timeline_manager import TimelineManager
from .troubleshooting_engine import TroubleshootingEngine
from .voice_interface import VoiceInterface
from .calculation_engine import CalculationEngine
from .self_repair import SelfRepair
from .perception_engine import PerceptionEngine
from .camera_capture import CameraCapture
from .media_player import MediaPlayer
from .api_server import APIServer
from .llm_engine import LLMEngine

__all__ = [
    'VORISCore',
    'SystemMonitor',
    'TimelineManager',
    'TroubleshootingEngine',
    'VoiceInterface',
    'CalculationEngine',
    'SelfRepair',
    'PerceptionEngine',
    'CameraCapture',
    'MediaPlayer',
    'APIServer',
    'LLMEngine'
]
