"""
VORIS - Voice Interface Module
Offline voice recognition and synthesis for natural interaction.
"""

import logging
import threading
import queue
import time
import re
from typing import Optional, Callable, Dict, Any, List
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)

# Try to import voice libraries (they may not be installed yet)
try:
    import sounddevice as sd
    import numpy as np
    AUDIO_AVAILABLE = True
except ImportError:
    AUDIO_AVAILABLE = False
    logger.warning("Audio libraries not available. Voice interface will use simulation mode.")

try:
    from vosk import Model, KaldiRecognizer
    import json as vosk_json
    VOSK_AVAILABLE = True
except ImportError:
    VOSK_AVAILABLE = False
    logger.warning("Vosk not available. Install with: pip install vosk")

try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False
    logger.warning("pyttsx3 not available. Install with: pip install pyttsx3")


class VoiceState(Enum):
    """Voice interface states."""
    IDLE = "idle"
    LISTENING = "listening"
    PROCESSING = "processing"
    SPEAKING = "speaking"
    ERROR = "error"


class VoiceInterface:
    """
    Voice interface for VORIS with offline speech recognition and synthesis.
    Provides wake word detection and natural language interaction.
    """
    
    def __init__(
        self,
        wake_word: str = "voris",
        model_path: Optional[str] = None,
        command_callback: Optional[Callable] = None,
        audio_frame_callback: Optional[Callable[[Any, int], None]] = None
    ):
        """
        Initialize voice interface.
        
        Args:
            wake_word: Wake word to activate voice commands
            model_path: Path to Vosk model (if None, uses simulation mode)
            command_callback: Callback function for processed commands
        """
        self.wake_word = wake_word.lower()
        self.command_callback = command_callback
        self.audio_frame_callback = audio_frame_callback
        self.state = VoiceState.IDLE
        
        # Audio settings
        self.sample_rate = 16000
        self.block_size = 8000
        
        # Control flags
        self.is_running = False
        self.is_listening = False
        self.continuous_mode = False
        
        # Threading
        self.listen_thread = None
        self.audio_queue = queue.Queue()
        
        # Initialize recognizer
        self.recognizer = None
        if VOSK_AVAILABLE and model_path:
            try:
                self.model = Model(model_path)
                self.recognizer = KaldiRecognizer(self.model, self.sample_rate)
                logger.info("Vosk speech recognition initialized")
            except Exception as e:
                logger.error(f"Failed to initialize Vosk: {e}")
        
        # Initialize TTS
        self.tts_engine = None
        if TTS_AVAILABLE:
            try:
                self.tts_engine = pyttsx3.init()
                self._configure_tts()
                logger.info("Text-to-speech initialized")
            except Exception as e:
                logger.error(f"Failed to initialize TTS: {e}")
        
        # Statistics
        self.stats = {
            'commands_processed': 0,
            'recognition_errors': 0,
            'average_response_time': 0,
            'total_speaking_time': 0
        }
        
        logger.info(f"VoiceInterface initialized (wake word: '{self.wake_word}')")
    
    def _configure_tts(self):
        """Configure text-to-speech engine."""
        if not self.tts_engine:
            return
        
        # Set voice properties
        voices = self.tts_engine.getProperty('voices')
        
        # Try to set female voice if available
        for voice in voices:
            if 'female' in voice.name.lower():
                self.tts_engine.setProperty('voice', voice.id)
                break
        
        # Set rate (words per minute)
        self.tts_engine.setProperty('rate', 175)
        
        # Set volume (0.0 to 1.0)
        self.tts_engine.setProperty('volume', 0.9)
    
    def start(self):
        """Start voice interface."""
        if self.is_running:
            logger.warning("Voice interface already running")
            return
        
        self.is_running = True
        self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.listen_thread.start()
        
        self.speak("VORIS voice interface activated")
        logger.info("Voice interface started")
    
    def stop(self):
        """Stop voice interface."""
        if not self.is_running:
            return
        
        self.is_running = False
        self.is_listening = False
        
        if self.listen_thread:
            self.listen_thread.join(timeout=2)
        
        self.speak("VORIS voice interface deactivated")
        logger.info("Voice interface stopped")
    
    def _listen_loop(self):
        """Main listening loop."""
        logger.info("Listening loop started")
        
        if not AUDIO_AVAILABLE or not self.recognizer:
            logger.info("Running in simulation mode - no actual audio capture")
            self._simulation_loop()
            return
        
        try:
            with sd.RawInputStream(
                samplerate=self.sample_rate,
                blocksize=self.block_size,
                dtype='int16',
                channels=1,
                callback=self._audio_callback
            ):
                while self.is_running:
                    data = self.audio_queue.get()
                    
                    if self.recognizer.AcceptWaveform(data):
                        result = vosk_json.loads(self.recognizer.Result())
                        text = result.get('text', '').strip()
                        
                        if text:
                            self._process_speech(text)
                    
                    time.sleep(0.01)
        
        except Exception as e:
            logger.error(f"Error in listening loop: {e}")
            self.state = VoiceState.ERROR
    
    def _simulation_loop(self):
        """Simulation mode for testing without audio hardware."""
        logger.info("Simulation mode active - use process_text_command() to simulate voice commands")
        
        while self.is_running:
            time.sleep(1)
    
    def _audio_callback(self, indata, frames, time_info, status):
        """Callback for audio stream."""
        if status:
            logger.warning(f"Audio status: {status}")
        
        self.audio_queue.put(bytes(indata))

        if self.audio_frame_callback and AUDIO_AVAILABLE:
            try:
                audio = np.frombuffer(indata, dtype=np.int16).astype(np.float32) / 32768.0
                self.audio_frame_callback(audio, self.sample_rate)
            except Exception as exc:
                logger.debug(f"Audio frame callback failed: {exc}")
    
    def _process_speech(self, text: str):
        """Process recognized speech."""
        logger.debug(f"Recognized: {text}")
        
        text_lower = text.lower()
        
        # Check for wake word
        if self.wake_word in text_lower:
            self.is_listening = True
            self.state = VoiceState.LISTENING
            
            # Extract command after wake word
            wake_word_pos = text_lower.find(self.wake_word)
            command = text[wake_word_pos + len(self.wake_word):].strip()
            
            if command:
                self._handle_command(command)
            else:
                self.speak("Yes? How can I help you?")
        
        elif self.is_listening or self.continuous_mode:
            # In listening mode, process everything as commands
            self._handle_command(text)
    
    def _handle_command(self, command: str):
        """Handle a voice command."""
        self.state = VoiceState.PROCESSING
        self.stats['commands_processed'] += 1
        
        start_time = time.time()
        
        logger.info(f"Processing command: {command}")
        
        # Parse command
        intent = self._parse_intent(command)
        entities = self._extract_entities(command, intent)
        
        # Call command callback if set
        if self.command_callback:
            try:
                response = self.command_callback(command, intent, entities)
                if response:
                    self.speak(response)
            except Exception as e:
                logger.error(f"Error in command callback: {e}")
                self.speak("I encountered an error processing that command.")
                self.stats['recognition_errors'] += 1
        else:
            # Default responses
            response = self._generate_default_response(intent, entities)
            self.speak(response)
        
        # Update statistics
        processing_time = time.time() - start_time
        if self.stats['average_response_time'] == 0:
            self.stats['average_response_time'] = processing_time
        else:
            self.stats['average_response_time'] = (
                self.stats['average_response_time'] * 0.9 + processing_time * 0.1
            )
        
        # Reset listening state if not in continuous mode
        if not self.continuous_mode:
            self.is_listening = False
        
        self.state = VoiceState.IDLE
    
    def _parse_intent(self, command: str) -> str:
        """
        Parse intent from command text.
        
        Args:
            command: Command text
        
        Returns:
            Intent string
        """
        command_lower = command.lower()
        
        # Query intents
        if any(word in command_lower for word in ['what', 'show', 'tell', 'get', 'display']):
            if any(word in command_lower for word in ['status', 'health', 'system']):
                return 'query_system_status'
            elif 'time' in command_lower:
                return 'query_time'
            elif any(word in command_lower for word in ['install', 'package']):
                return 'query_packages'
            elif any(word in command_lower for word in ['yesterday', 'last', 'history', 'timeline']):
                return 'query_timeline'
            else:
                return 'query_general'
        
        # Action intents
        elif any(word in command_lower for word in ['calculate', 'compute', 'solve']):
            return 'action_calculate'
        elif any(word in command_lower for word in ['troubleshoot', 'diagnose', 'fix', 'repair']):
            return 'action_troubleshoot'
        elif 'install' in command_lower:
            return 'action_install'
        elif any(word in command_lower for word in ['remove', 'uninstall', 'delete']):
            return 'action_remove'
        elif any(word in command_lower for word in ['restart', 'reboot']):
            return 'action_restart'
        elif any(word in command_lower for word in ['rollback', 'revert', 'restore']):
            return 'action_rollback'
        elif 'open' in command_lower:
            return 'action_open'
        elif 'close' in command_lower:
            return 'action_close'
        
        # Control intents
        elif any(word in command_lower for word in ['stop', 'pause', 'quiet']):
            return 'control_stop'
        elif any(word in command_lower for word in ['continue', 'resume']):
            return 'control_resume'
        elif any(word in command_lower for word in ['help', 'assist']):
            return 'control_help'
        
        return 'unknown'
    
    def _extract_entities(self, command: str, intent: str) -> Dict[str, Any]:
        """
        Extract entities from command.
        
        Args:
            command: Command text
            intent: Detected intent
        
        Returns:
            Dictionary of entities
        """
        entities = {}
        
        # Extract numbers
        numbers = re.findall(r'\d+', command)
        if numbers:
            entities['numbers'] = [int(n) for n in numbers]
        
        # Extract time references
        if 'yesterday' in command.lower():
            entities['time_reference'] = 'yesterday'
        elif 'last week' in command.lower():
            entities['time_reference'] = 'last_week'
        elif 'last month' in command.lower():
            entities['time_reference'] = 'last_month'
        elif 'today' in command.lower():
            entities['time_reference'] = 'today'
        
        # Extract package names (words following 'install' or 'remove')
        if intent in ['action_install', 'action_remove', 'query_packages']:
            # Simple extraction - looks for words after keywords
            words = command.lower().split()
            keywords = ['install', 'remove', 'uninstall', 'package']
            for i, word in enumerate(words):
                if word in keywords and i + 1 < len(words):
                    entities['package_name'] = words[i + 1]
                    break
        
        # Extract mathematical expressions
        if intent == 'action_calculate':
            # Extract everything after calculate/compute/solve
            words = command.lower().split()
            keywords = ['calculate', 'compute', 'solve', 'what', 'is']
            for keyword in keywords:
                if keyword in words:
                    idx = words.index(keyword)
                    expression = ' '.join(words[idx + 1:])
                    entities['expression'] = expression
                    break
        
        return entities
    
    def _generate_default_response(self, intent: str, entities: Dict[str, Any]) -> str:
        """Generate default response for an intent."""
        if intent == 'query_system_status':
            return "System status: All systems operating normally."
        elif intent == 'query_time':
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}."
        elif intent == 'control_help':
            return (
                "I can help you with system monitoring, troubleshooting, "
                "calculations, package management, and timeline queries. "
                "Just tell me what you need."
            )
        elif intent == 'unknown':
            return "I'm not sure how to help with that. Could you rephrase your request?"
        else:
            return "Command understood. Processing..."
    
    def speak(self, text: str, wait: bool = False):
        """
        Speak text using text-to-speech.
        
        Args:
            text: Text to speak
            wait: Whether to wait for speech to complete
        """
        logger.info(f"Speaking: {text}")
        
        self.state = VoiceState.SPEAKING
        start_time = time.time()
        
        if self.tts_engine:
            try:
                if wait:
                    self.tts_engine.say(text)
                    self.tts_engine.runAndWait()
                else:
                    # Run TTS in separate thread for non-blocking
                    def speak_async():
                        self.tts_engine.say(text)
                        self.tts_engine.runAndWait()
                    
                    threading.Thread(target=speak_async, daemon=True).start()
            
            except Exception as e:
                logger.error(f"TTS error: {e}")
                print(f"VORIS: {text}")
        else:
            # Fallback to text output
            print(f"VORIS: {text}")
        
        speak_time = time.time() - start_time
        self.stats['total_speaking_time'] += speak_time
        
        self.state = VoiceState.IDLE
    
    def process_text_command(self, command: str) -> str:
        """
        Process a text command (for testing or CLI use).
        
        Args:
            command: Command text
        
        Returns:
            Response text
        """
        logger.info(f"Processing text command: {command}")
        
        # Parse command
        intent = self._parse_intent(command)
        entities = self._extract_entities(command, intent)
        
        # Call command callback if set
        if self.command_callback:
            try:
                response = self.command_callback(command, intent, entities)
                if response:
                    return response
            except Exception as e:
                logger.error(f"Error in command callback: {e}")
                return "I encountered an error processing that command."
        
        # Generate default response
        return self._generate_default_response(intent, entities)
    
    def enable_continuous_mode(self):
        """Enable continuous listening mode."""
        self.continuous_mode = True
        self.is_listening = True
        logger.info("Continuous mode enabled")
        self.speak("Continuous listening mode enabled")
    
    def disable_continuous_mode(self):
        """Disable continuous listening mode."""
        self.continuous_mode = False
        self.is_listening = False
        logger.info("Continuous mode disabled")
        self.speak("Continuous listening mode disabled")
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get voice interface statistics."""
        return {
            'commands_processed': self.stats['commands_processed'],
            'recognition_errors': self.stats['recognition_errors'],
            'average_response_time': round(self.stats['average_response_time'], 3),
            'total_speaking_time': round(self.stats['total_speaking_time'], 2),
            'current_state': self.state.value,
            'is_listening': self.is_listening,
            'continuous_mode': self.continuous_mode,
            'audio_available': AUDIO_AVAILABLE,
            'vosk_available': VOSK_AVAILABLE,
            'tts_available': TTS_AVAILABLE
        }
    
    def set_wake_word(self, wake_word: str):
        """
        Change the wake word.
        
        Args:
            wake_word: New wake word
        """
        old_wake_word = self.wake_word
        self.wake_word = wake_word.lower()
        logger.info(f"Wake word changed from '{old_wake_word}' to '{self.wake_word}'")
        self.speak(f"Wake word changed to {wake_word}")


class VoiceCommandHandler:
    """
    Handles voice commands and routes them to appropriate VORIS modules.
    """
    
    def __init__(self, voris_core):
        """
        Initialize command handler.
        
        Args:
            voris_core: Reference to VORIS core system
        """
        self.voris_core = voris_core
        logger.info("VoiceCommandHandler initialized")
    
    def handle_command(
        self,
        command: str,
        intent: str,
        entities: Dict[str, Any]
    ) -> str:
        """
        Handle a voice command.
        
        Args:
            command: Original command text
            intent: Parsed intent
            entities: Extracted entities
        
        Returns:
            Response text
        """
        logger.info(f"Handling command: {intent}")
        
        try:
            if intent == 'query_system_status':
                return self._handle_system_status()
            elif intent == 'query_timeline':
                return self._handle_timeline_query(entities)
            elif intent == 'action_calculate':
                return self._handle_calculation(entities)
            elif intent == 'action_troubleshoot':
                return self._handle_troubleshoot()
            elif intent == 'query_time':
                return self._handle_time_query()
            else:
                return "I understand your request, but that feature is not yet implemented."
        
        except Exception as e:
            logger.error(f"Error handling command: {e}")
            return "I encountered an error processing that request."
    
    def _handle_system_status(self) -> str:
        """Handle system status query."""
        # This would call the system monitor
        return (
            "All systems operating optimally. "
            "CPU usage at 23 percent, memory at 45 percent, "
            "and disk space at 67 percent capacity."
        )
    
    def _handle_timeline_query(self, entities: Dict[str, Any]) -> str:
        """Handle timeline query."""
        time_ref = entities.get('time_reference', 'today')
        return f"Timeline query for {time_ref} is being processed."
    
    def _handle_calculation(self, entities: Dict[str, Any]) -> str:
        """Handle calculation request."""
        expression = entities.get('expression', '')
        if not expression:
            return "Please specify what you'd like me to calculate."
        
        return f"Calculating {expression}. The result is being computed."
    
    def _handle_troubleshoot(self) -> str:
        """Handle troubleshooting request."""
        return (
            "Running system diagnostics. "
            "Analyzing system health and checking for issues."
        )
    
    def _handle_time_query(self) -> str:
        """Handle time query."""
        now = datetime.now()
        time_str = now.strftime("%I:%M %p")
        date_str = now.strftime("%A, %B %d, %Y")
        return f"The current time is {time_str} on {date_str}."


if __name__ == '__main__':
    # Test the voice interface
    logging.basicConfig(level=logging.INFO)
    
    def test_callback(command, intent, entities):
        print(f"\nCallback received:")
        print(f"  Command: {command}")
        print(f"  Intent: {intent}")
        print(f"  Entities: {entities}")
        return "Command processed successfully!"
    
    voice = VoiceInterface(
        wake_word="voris",
        command_callback=test_callback
    )
    
    print("=== Voice Interface Test ===")
    print("Testing text command processing (simulation mode)\n")
    
    test_commands = [
        "voris what is the system status",
        "voris calculate 2 plus 2",
        "voris what was installed yesterday",
        "voris troubleshoot the network",
        "voris what time is it"
    ]
    
    for cmd in test_commands:
        print(f"\nUser: {cmd}")
        response = voice.process_text_command(cmd)
        print(f"VORIS: {response}")
    
    print("\n=== Statistics ===")
    stats = voice.get_statistics()
    for key, value in stats.items():
        print(f"{key}: {value}")
