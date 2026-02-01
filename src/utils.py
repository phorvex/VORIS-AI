"""
VORIS - Utility Functions
Common helper functions used across VORIS modules.
"""

import os
import sys
import json
import yaml
import logging
from typing import Any, Dict, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


def load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    """
    Load VORIS configuration file.
    
    Args:
        config_path: Path to config file (default: config/config.yaml)
    
    Returns:
        Configuration dictionary
    """
    if config_path is None:
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_path = os.path.join(root_dir, 'config', 'config.yaml')
    
    if not os.path.exists(config_path):
        logger.warning(f"Config file not found: {config_path}, using defaults")
        return get_default_config()
    
    try:
        with open(config_path, 'r') as f:
            if config_path.endswith('.yaml') or config_path.endswith('.yml'):
                config = yaml.safe_load(f)
            elif config_path.endswith('.json'):
                config = json.load(f)
            else:
                logger.error(f"Unsupported config format: {config_path}")
                return get_default_config()
        
        logger.info(f"Configuration loaded from {config_path}")
        return config
    
    except Exception as e:
        logger.error(f"Failed to load config: {e}")
        return get_default_config()


def get_default_config() -> Dict[str, Any]:
    """Get default configuration."""
    return {
        'system': {
            'version': '1.0.0',
            'log_level': 'INFO',
            'data_retention_days': 90,
            'auto_backup': True,
            'backup_interval_hours': 24
        },
        'system_monitor': {
            'poll_interval_seconds': 5,
            'history_size': 1000,
            'thresholds': {
                'cpu_warning': 85.0,
                'cpu_critical': 95.0,
                'memory_warning': 85.0,
                'memory_critical': 95.0,
                'disk_warning': 90.0,
                'disk_critical': 98.0
            }
        },
        'voice': {
            'enabled': True,
            'wake_word': 'voris',
            'continuous_mode': False
        },
        'features': {
            'voice_interface': True,
            'system_monitoring': True,
            'troubleshooting': True,
            'calculations': True,
            'timeline_tracking': True,
            'self_repair': True,
            'perception': True
        },
        'perception': {
            'enabled': True,
            'face': {
                'enabled': True,
                'match_threshold': 0.6,
                'haar_cascade_path': None
            },
            'voice': {
                'enabled': True,
                'match_threshold': 0.75,
                'sample_rate': 16000
            },
            'body_language': {
                'enabled': True,
                'model_complexity': 1,
                'min_detection_confidence': 0.5,
                'min_tracking_confidence': 0.5
            },
            'patterns': {
                'window_seconds': 30,
                'max_events': 500
            }
        },
        'camera': {
            'enabled': True,
            'device_index': 0,
            'fps': 10,
            'width': None,
            'height': None,
            'source_name': 'camera0'
        },
        'media': {
            'enabled': True
        },
        'api_server': {
            'enabled': True,
            'host': '0.0.0.0',
            'port': 8080
        }
    }


def save_config(config: Dict[str, Any], config_path: Optional[str] = None) -> bool:
    """
    Save configuration to file.
    
    Args:
        config: Configuration dictionary
        config_path: Path to save config (default: config/config.yaml)
    
    Returns:
        True if successful
    """
    if config_path is None:
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_path = os.path.join(root_dir, 'config', 'config.yaml')
    
    try:
        os.makedirs(os.path.dirname(config_path), exist_ok=True)
        
        with open(config_path, 'w') as f:
            if config_path.endswith('.yaml') or config_path.endswith('.yml'):
                yaml.dump(config, f, default_flow_style=False)
            elif config_path.endswith('.json'):
                json.dump(config, f, indent=2)
            else:
                logger.error(f"Unsupported config format: {config_path}")
                return False
        
        logger.info(f"Configuration saved to {config_path}")
        return True
    
    except Exception as e:
        logger.error(f"Failed to save config: {e}")
        return False


def format_bytes(bytes_value: int) -> str:
    """
    Convert bytes to human-readable format.
    
    Args:
        bytes_value: Number of bytes
    
    Returns:
        Formatted string (e.g., "1.5 GB")
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB', 'PB']:
        if bytes_value < 1024.0:
            return f"{bytes_value:.2f} {unit}"
        bytes_value /= 1024.0
    return f"{bytes_value:.2f} EB"


def format_duration(seconds: float) -> str:
    """
    Format duration in seconds to human-readable string.
    
    Args:
        seconds: Duration in seconds
    
    Returns:
        Formatted string (e.g., "2 hours 15 minutes")
    """
    if seconds < 60:
        return f"{int(seconds)} seconds"
    
    minutes = int(seconds // 60)
    if minutes < 60:
        return f"{minutes} minute{'s' if minutes != 1 else ''}"
    
    hours = int(minutes // 60)
    remaining_minutes = minutes % 60
    
    if hours < 24:
        if remaining_minutes == 0:
            return f"{hours} hour{'s' if hours != 1 else ''}"
        return f"{hours} hour{'s' if hours != 1 else ''} {remaining_minutes} minute{'s' if remaining_minutes != 1 else ''}"
    
    days = int(hours // 24)
    remaining_hours = hours % 24
    
    if remaining_hours == 0:
        return f"{days} day{'s' if days != 1 else ''}"
    return f"{days} day{'s' if days != 1 else ''} {remaining_hours} hour{'s' if remaining_hours != 1 else ''}"


def format_timestamp(timestamp: str) -> str:
    """
    Format ISO timestamp to human-readable string.
    
    Args:
        timestamp: ISO format timestamp
    
    Returns:
        Formatted string
    """
    try:
        dt = datetime.fromisoformat(timestamp)
        return dt.strftime("%B %d, %Y at %I:%M %p")
    except:
        return timestamp


def validate_path(path: str, must_exist: bool = False) -> bool:
    """
    Validate file/directory path.
    
    Args:
        path: Path to validate
        must_exist: Whether path must already exist
    
    Returns:
        True if valid
    """
    try:
        if must_exist:
            return os.path.exists(path)
        else:
            # Check if parent directory exists or can be created
            parent = os.path.dirname(path)
            return os.path.exists(parent) or os.access(os.path.dirname(parent), os.W_OK)
    except:
        return False


def ensure_directory(path: str) -> bool:
    """
    Ensure directory exists, create if necessary.
    
    Args:
        path: Directory path
    
    Returns:
        True if directory exists or was created
    """
    try:
        os.makedirs(path, exist_ok=True)
        return True
    except Exception as e:
        logger.error(f"Failed to create directory {path}: {e}")
        return False


def is_root() -> bool:
    """Check if running as root/administrator."""
    return os.geteuid() == 0 if hasattr(os, 'geteuid') else False


def get_voris_root() -> str:
    """Get VORIS root directory."""
    # Assuming this file is in src/utils.py
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def safe_import(module_name: str) -> Optional[Any]:
    """
    Safely import a module.
    
    Args:
        module_name: Module to import
    
    Returns:
        Imported module or None
    """
    try:
        return __import__(module_name)
    except ImportError:
        logger.debug(f"Module {module_name} not available")
        return None


def check_dependencies() -> Dict[str, bool]:
    """
    Check if optional dependencies are available.
    
    Returns:
        Dictionary of dependency availability
    """
    dependencies = {
        'psutil': False,
        'numpy': False,
        'scipy': False,
        'sympy': False,
        'vosk': False,
        'pyttsx3': False,
        'sounddevice': False,
        'yaml': False,
        'cv2': False,
        'mediapipe': False,
        'face_recognition': False,
        'resemblyzer': False,
        'vlc': False,
        'fastapi': False,
        'uvicorn': False
    }
    
    for dep in dependencies:
        dependencies[dep] = safe_import(dep) is not None
    
    return dependencies


def get_system_info() -> Dict[str, str]:
    """Get basic system information."""
    import platform
    
    return {
        'os': platform.system(),
        'os_version': platform.version(),
        'architecture': platform.machine(),
        'python_version': platform.python_version(),
        'hostname': platform.node()
    }


class ColoredFormatter(logging.Formatter):
    """Colored log formatter for terminal output."""
    
    COLORS = {
        'DEBUG': '\033[36m',     # Cyan
        'INFO': '\033[32m',      # Green
        'WARNING': '\033[33m',   # Yellow
        'ERROR': '\033[31m',     # Red
        'CRITICAL': '\033[35m',  # Magenta
    }
    RESET = '\033[0m'
    
    def format(self, record):
        log_color = self.COLORS.get(record.levelname, self.RESET)
        record.levelname = f"{log_color}{record.levelname}{self.RESET}"
        return super().format(record)


def setup_logging(log_level: str = "INFO", log_file: Optional[str] = None):
    """
    Setup logging configuration.
    
    Args:
        log_level: Logging level
        log_file: Optional log file path
    """
    # Create logger
    logger = logging.getLogger()
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # Console handler with colors
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(ColoredFormatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    ))
    logger.addHandler(console_handler)
    
    # File handler if specified
    if log_file:
        ensure_directory(os.path.dirname(log_file))
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        ))
        logger.addHandler(file_handler)


if __name__ == '__main__':
    # Test utilities
    print("=== VORIS Utilities Test ===\n")
    
    print("1. System Information:")
    sys_info = get_system_info()
    for key, value in sys_info.items():
        print(f"   {key}: {value}")
    
    print("\n2. Dependencies:")
    deps = check_dependencies()
    for dep, available in deps.items():
        status = "✓" if available else "✗"
        print(f"   {status} {dep}")
    
    print("\n3. Format Tests:")
    print(f"   Bytes: {format_bytes(1536000000)}")
    print(f"   Duration: {format_duration(7265)}")
    print(f"   Timestamp: {format_timestamp(datetime.now().isoformat())}")
    
    print("\n4. Configuration:")
    config = get_default_config()
    print(f"   Version: {config['system']['version']}")
    print(f"   Wake word: {config['voice']['wake_word']}")
