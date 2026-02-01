"""
VORIS - Camera Capture Module
Captures frames from a camera device and forwards them to a callback.
"""

import logging
import threading
import time
from typing import Callable, Optional, Any, Dict

logger = logging.getLogger(__name__)

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False


class CameraCapture:
    """Camera capture worker for real-time frame acquisition."""

    def __init__(
        self,
        device_index: int = 0,
        frame_callback: Optional[Callable[[Any, str], None]] = None,
        fps: int = 10,
        width: Optional[int] = None,
        height: Optional[int] = None,
        source_name: Optional[str] = None,
        config: Optional[Dict[str, Any]] = None
    ):
        self.device_index = device_index
        self.frame_callback = frame_callback
        self.fps = max(1, int(fps))
        self.width = width
        self.height = height
        self.source_name = source_name or f"camera{device_index}"
        self.config = config or {}

        self._running = False
        self._thread = None
        self._cap = None

    def start(self):
        if not OPENCV_AVAILABLE:
            logger.warning("OpenCV not available; camera capture disabled")
            return
        if self._running:
            return

        self._running = True
        self._thread = threading.Thread(target=self._capture_loop, daemon=True)
        self._thread.start()
        logger.info("CameraCapture started (%s)", self.source_name)

    def stop(self):
        if not self._running:
            return
        self._running = False
        if self._thread:
            self._thread.join(timeout=2)
        if self._cap:
            self._cap.release()
            self._cap = None
        logger.info("CameraCapture stopped (%s)", self.source_name)

    def _capture_loop(self):
        self._cap = cv2.VideoCapture(self.device_index)
        if self.width:
            self._cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        if self.height:
            self._cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)

        if not self._cap.isOpened():
            logger.error("Failed to open camera %s", self.device_index)
            self._running = False
            return

        frame_interval = 1.0 / float(self.fps)
        last_frame_time = 0.0

        while self._running:
            now = time.time()
            if now - last_frame_time < frame_interval:
                time.sleep(0.005)
                continue

            ret, frame = self._cap.read()
            if not ret:
                time.sleep(0.05)
                continue

            last_frame_time = now
            if self.frame_callback:
                try:
                    self.frame_callback(frame, self.source_name)
                except Exception as exc:
                    logger.debug("Frame callback failed: %s", exc)
