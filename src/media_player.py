"""
VORIS - Media Player Module
Cross-platform audio/video playback with optional VLC backend.
"""

import logging
import os
import platform
import subprocess
from typing import Optional, Dict, Any
from urllib.parse import urlparse

logger = logging.getLogger(__name__)

try:
    import vlc  # python-vlc
    VLC_AVAILABLE = True
except ImportError:
    VLC_AVAILABLE = False


class MediaPlayer:
    """Unified media player abstraction."""

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.enabled = self.config.get("enabled", True)
        self._player = None
        self._backend = "vlc" if VLC_AVAILABLE else "system"

        if VLC_AVAILABLE:
            try:
                self._player = vlc.MediaPlayer()
            except Exception as exc:
                logger.warning("Failed to initialize VLC player: %s", exc)
                self._player = None
                self._backend = "system"

    def play(self, source: str) -> bool:
        if not self.enabled:
            return False

        if self._backend == "vlc" and self._player:
            try:
                media = vlc.Media(source)
                self._player.set_media(media)
                self._player.play()
                return True
            except Exception as exc:
                logger.error("VLC play failed: %s", exc)
                return False

        return self._open_with_system(source)

    def pause(self) -> bool:
        if self._player:
            try:
                self._player.pause()
                return True
            except Exception:
                return False
        return False

    def stop(self) -> bool:
        if self._player:
            try:
                self._player.stop()
                return True
            except Exception:
                return False
        return False

    def set_volume(self, volume: int) -> bool:
        if self._player:
            try:
                self._player.audio_set_volume(int(volume))
                return True
            except Exception:
                return False
        return False

    def seek(self, seconds: float) -> bool:
        if self._player:
            try:
                self._player.set_time(int(seconds * 1000))
                return True
            except Exception:
                return False
        return False

    def status(self) -> Dict[str, Any]:
        if self._player:
            try:
                return {
                    "backend": self._backend,
                    "state": int(self._player.get_state()),
                    "time_ms": int(self._player.get_time()),
                    "length_ms": int(self._player.get_length())
                }
            except Exception:
                pass
        return {"backend": self._backend, "state": "unknown"}

    def _open_with_system(self, source: str) -> bool:
        try:
            if platform.system() == "Windows":
                os.startfile(source)  # type: ignore[attr-defined]
            elif platform.system() == "Darwin":
                subprocess.Popen(["open", source])
            else:
                subprocess.Popen(["xdg-open", source])
            return True
        except Exception as exc:
            logger.error("System media open failed: %s", exc)
            return False

    @staticmethod
    def is_valid_source(source: str) -> bool:
        parsed = urlparse(source)
        return bool(parsed.scheme) or os.path.exists(source)
