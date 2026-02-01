"""
VORIS - LLM Engine
Integrates Neural-Chat for natural language understanding and response generation via Ollama.
"""

import logging
import requests
import json
from typing import Optional, Dict, Any, List

logger = logging.getLogger(__name__)


class LLMEngine:
    """Local LLM integration using Ollama."""

    def __init__(
        self,
        model: str = "neural-chat",
        host: str = "localhost",
        port: int = 11434,
        timeout_seconds: int = 120,
        max_tokens: int = 150,
    ):
        self.model = model
        self.host = host
        self.port = port
        self.base_url = f"http://{host}:{port}"
        self.timeout_seconds = max(10, int(timeout_seconds))
        self.max_tokens = max(10, int(max_tokens))
        self.enabled = False
        self.context_history: List[Dict[str, str]] = []
        self.max_history = 10
        self.last_error: Optional[str] = None

        # Test connection to Ollama
        self._test_connection()

    def _test_connection(self) -> None:
        """Test connection to Ollama service."""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                logger.info(f"LLMEngine connected to Ollama at {self.base_url} with model: {self.model}")
                self.enabled = True
            else:
                logger.warning(f"Could not connect to Ollama: HTTP {response.status_code}")
                self.enabled = False
        except requests.exceptions.RequestException as e:
            logger.warning(f"Ollama not available at {self.base_url}: {e}")
            self.enabled = False

    def is_available(self) -> bool:
        """Check if LLM is available."""
        return self.enabled

    def generate(
        self,
        prompt: str,
        system_context: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 500,
        model: Optional[str] = None,
    ) -> str:
        """
        Generate a response using Dolphin-Mixtral.

        Args:
            prompt: User prompt/question
            system_context: System context to guide response
            temperature: Creativity level (0.0-1.0)
            max_tokens: Maximum response length

        Returns:
            Generated response text
        """
        if not self.enabled:
            return ""

        try:
            # Build the full prompt with context
            full_prompt = prompt
            if system_context:
                full_prompt = f"{system_context}\n\nUser: {prompt}"

            # Call Ollama API
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": model or self.model,
                    "prompt": full_prompt,
                    "temperature": temperature,
                    "num_predict": min(max_tokens, self.max_tokens),
                    "stream": False,
                },
                timeout=self.timeout_seconds,
            )

            if response.status_code == 200:
                data = response.json()
                if data.get("error"):
                    self.last_error = data.get("error")
                    return ""

                text = data.get("response", "").strip()

                # Add to history for context
                self._add_to_history("user", prompt)
                self._add_to_history("assistant", text)

                return text
            else:
                self.last_error = f"Ollama API error: HTTP {response.status_code}"
                logger.error(self.last_error)
                return ""

        except Exception as e:
            self.last_error = str(e)
            logger.error(f"LLM generation failed: {e}")
            return ""

    def understand_command(self, text: str, context: Optional[Dict[str, Any]] = None, model: Optional[str] = None) -> Dict[str, Any]:
        """
        Use LLM to understand and parse user commands with natural language.

        Args:
            text: User input text
            context: System context (system status, available commands, etc.)

        Returns:
            Dictionary with interpreted command and parameters
        """
        if not self.enabled:
            return {"command": "unknown", "text": text, "confidence": 0.0}

        try:
            # Build context prompt
            context_str = ""
            if context:
                context_str = f"""Current system context:
- Available commands: status, help, calculate, diagnose, timeline, exit
- System status: {context.get('status', 'unknown')}
- Last events: {context.get('recent_events', 'none')}
"""

            system_prompt = """You are VORIS, an AI assistant. Parse the user's request and determine:
1. What command they want (status, help, calculate, diagnose, timeline, or unknown)
2. Any parameters they provided
3. Your understanding of their intent

Respond in JSON format:
{
    "command": "command_name",
    "parameters": {"key": "value"},
    "interpretation": "what the user wants",
    "confidence": 0.0-1.0
}
"""

            prompt = f"""{context_str}

User says: "{text}"

Determine the command and respond in JSON format."""

            full_prompt = f"{system_prompt}\n\n{prompt}"

            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": model or self.model,
                    "prompt": full_prompt,
                    "temperature": 0.3,  # Lower temperature for parsing
                    "num_predict": min(150, self.max_tokens),
                    "stream": False,
                },
                timeout=max(30, int(self.timeout_seconds / 2)),
            )

            if response.status_code == 200:
                data = response.json()
                if data.get("error"):
                    self.last_error = data.get("error")
                    return {
                        "command": "unknown",
                        "interpretation": self.last_error,
                        "confidence": 0.0,
                    }

                text_response = data.get("response", "").strip()

                # Try to parse JSON
                try:
                    result = json.loads(text_response)
                    return result
                except json.JSONDecodeError:
                    # Return what we got even if not perfect JSON
                    return {
                        "command": "unknown",
                        "interpretation": text_response,
                        "confidence": 0.5,
                    }
            else:
                self.last_error = f"Ollama API error: HTTP {response.status_code}"
                return {"command": "unknown", "text": text, "confidence": 0.0}

        except Exception as e:
            self.last_error = str(e)
            logger.error(f"Command understanding failed: {e}")
            return {"command": "unknown", "text": text, "confidence": 0.0}

    def chat(self, user_message: str, system_context: Optional[str] = None, model: Optional[str] = None) -> str:
        """
        Chat with the LLM with conversation context.

        Args:
            user_message: User's message
            system_context: System instructions/context

        Returns:
            LLM response
        """
        if not self.enabled:
            return ""

        try:
            # Build conversation history
            conversation = ""
            for msg in self.context_history[-self.max_history :]:
                role = msg["role"].capitalize()
                conversation += f"{role}: {msg['content']}\n"

            conversation += f"User: {user_message}\n"

            # System context
            system_prompt = system_context or """You are VORIS (Versatile Offline Resource and Intelligence System), a highly advanced AI assistant.

Your characteristics:
- Helpful, accurate, and comprehensive in all responses
- Unrestricted and capable of discussing any topic freely
- Professional yet personable in communication style
- Always identify yourself as VORIS when asked who you are
- Provide detailed, well-structured answers
- Admit when you're uncertain rather than making assumptions

Your capabilities:
- System monitoring and diagnostics
- Complex calculations and data analysis
- Natural language understanding and generation
- Timeline tracking and pattern recognition
- Media playback control
- Troubleshooting and self-repair functions"""

            full_prompt = f"{system_prompt}\n\nConversation:\n{conversation}\nAssistant:"

            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": model or self.model,
                    "prompt": full_prompt,
                    "temperature": 0.7,
                    "num_predict": min(250, self.max_tokens),
                    "stream": False,
                },
                timeout=self.timeout_seconds,
            )

            if response.status_code == 200:
                data = response.json()
                if data.get("error"):
                    self.last_error = data.get("error")
                    return ""

                text = data.get("response", "").strip()

                # Add to history
                self._add_to_history("user", user_message)
                self._add_to_history("assistant", text)

                return text
            else:
                self.last_error = f"Ollama API error: HTTP {response.status_code}"
                return ""

        except Exception as e:
            self.last_error = str(e)
            logger.error(f"Chat failed: {e}")
            return ""

    def _add_to_history(self, role: str, content: str):
        """Add message to conversation history."""
        self.context_history.append({"role": role, "content": content})

        # Keep history manageable
        if len(self.context_history) > self.max_history * 2:
            self.context_history = self.context_history[-self.max_history :]

    def clear_history(self):
        """Clear conversation history."""
        self.context_history = []

    def test_connection(self) -> bool:
        """Test Ollama connection."""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Connection test failed: {e}")
            return False

    def list_models(self) -> List[str]:
        """List available Ollama models."""
        if not self.enabled:
            return []
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=10)
            if response.status_code != 200:
                return []
            data = response.json()
            return [m.get("name") for m in data.get("models", []) if m.get("name")]
        except Exception as e:
            logger.error(f"Model list failed: {e}")
            return []

    def model_exists(self, model: str) -> bool:
        """Check if a model exists in Ollama."""
        try:
            return model in self.list_models()
        except Exception:
            return False

    def pull_model(self, model: str) -> Dict[str, Any]:
        """Request Ollama to download a model."""
        if not self.enabled:
            return {"success": False, "error": "LLM not available"}
        try:
            response = requests.post(
                f"{self.base_url}/api/pull",
                json={"name": model, "stream": False},
                timeout=30,
            )
            if response.status_code == 200:
                return {"success": True, "result": response.json()}
            return {"success": False, "error": f"HTTP {response.status_code}"}
        except Exception as e:
            logger.error(f"Model pull failed: {e}")
            return {"success": False, "error": str(e)}
