"""
VORIS - Perception Engine
Advanced multi-modal recognition for faces, voices, body language, and patterns.
"""

import logging
import threading
import queue
import time
from datetime import datetime
from typing import Any, Dict, List, Optional, Callable, Tuple
from collections import deque

logger = logging.getLogger(__name__)

# Optional dependencies
try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False

try:
    import face_recognition
    FACE_RECOGNITION_AVAILABLE = True
except ImportError:
    FACE_RECOGNITION_AVAILABLE = False

try:
    import mediapipe as mp
    # Try to access solutions to verify API availability
    _test = mp.solutions.pose if hasattr(mp, 'solutions') else None
    MEDIAPIPE_AVAILABLE = _test is not None
except (ImportError, AttributeError):
    MEDIAPIPE_AVAILABLE = False
    mp = None

try:
    from resemblyzer import VoiceEncoder, preprocess_wav
    RESEMBLYZER_AVAILABLE = True
except ImportError:
    RESEMBLYZER_AVAILABLE = False


class FaceRecognitionModule:
    """Face detection and recognition module."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.enabled = config.get("enabled", True)
        self.match_threshold = float(config.get("match_threshold", 0.6))
        self.known_faces: Dict[str, Any] = {}

        self._cascade = None
        if OPENCV_AVAILABLE:
            cascade_path = config.get("haar_cascade_path")
            if cascade_path:
                self._cascade = cv2.CascadeClassifier(cascade_path)

    def load_known_faces(self, database_path: str) -> bool:
        """Load known face embeddings from disk (numpy .npz)."""
        if not NUMPY_AVAILABLE:
            logger.warning("NumPy not available; cannot load face database")
            return False

        try:
            data = np.load(database_path, allow_pickle=True)
            self.known_faces = {k: data[k] for k in data.files}
            logger.info("Loaded %d face embeddings", len(self.known_faces))
            return True
        except Exception as exc:
            logger.error("Failed to load face database: %s", exc)
            return False

    def save_known_faces(self, database_path: str) -> bool:
        """Save known face embeddings to disk (numpy .npz)."""
        if not NUMPY_AVAILABLE:
            logger.warning("NumPy not available; cannot save face database")
            return False

        try:
            np.savez_compressed(database_path, **self.known_faces)
            logger.info("Saved %d face embeddings", len(self.known_faces))
            return True
        except Exception as exc:
            logger.error("Failed to save face database: %s", exc)
            return False

    def register_face(self, name: str, frame_bgr: Any) -> bool:
        """Register a face from a frame (BGR image)."""
        if not self.enabled or not FACE_RECOGNITION_AVAILABLE:
            return False

        frame_rgb = frame_bgr[:, :, ::-1]
        encodings = face_recognition.face_encodings(frame_rgb)
        if not encodings:
            return False

        self.known_faces[name] = encodings[0]
        return True

    def identify_faces(self, frame_bgr: Any) -> List[Dict[str, Any]]:
        """Identify faces in a frame and return structured results."""
        if not self.enabled:
            return []

        results: List[Dict[str, Any]] = []

        if FACE_RECOGNITION_AVAILABLE:
            frame_rgb = frame_bgr[:, :, ::-1]
            locations = face_recognition.face_locations(frame_rgb)
            encodings = face_recognition.face_encodings(frame_rgb, locations)

            for (top, right, bottom, left), encoding in zip(locations, encodings):
                name, confidence = self._match_face(encoding)
                results.append({
                    "label": name or "unknown",
                    "confidence": confidence,
                    "box": [int(left), int(top), int(right), int(bottom)]
                })

        elif OPENCV_AVAILABLE and self._cascade is not None:
            gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
            faces = self._cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
            for (x, y, w, h) in faces:
                results.append({
                    "label": "unknown",
                    "confidence": 0.0,
                    "box": [int(x), int(y), int(x + w), int(y + h)]
                })

        return results

    def _match_face(self, encoding: Any) -> Tuple[Optional[str], float]:
        if not self.known_faces or not NUMPY_AVAILABLE:
            return None, 0.0

        best_name = None
        best_score = 0.0

        for name, ref in self.known_faces.items():
            score = float(self._cosine_similarity(encoding, ref))
            if score > best_score:
                best_score = score
                best_name = name

        if best_score >= self.match_threshold:
            return best_name, best_score

        return None, best_score

    def _cosine_similarity(self, a: Any, b: Any) -> float:
        if not NUMPY_AVAILABLE:
            return 0.0

        a = np.asarray(a)
        b = np.asarray(b)
        denom = (np.linalg.norm(a) * np.linalg.norm(b))
        if denom == 0:
            return 0.0
        return float(np.dot(a, b) / denom)


class VoiceRecognitionModule:
    """Speaker recognition using voice embeddings."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.enabled = config.get("enabled", True)
        self.match_threshold = float(config.get("match_threshold", 0.75))
        self.sample_rate = int(config.get("sample_rate", 16000))
        self.known_voices: Dict[str, Any] = {}
        self.encoder = VoiceEncoder() if RESEMBLYZER_AVAILABLE else None

    def register_voice(self, name: str, audio: Any, sample_rate: Optional[int] = None) -> bool:
        """Register a speaker embedding from raw audio samples."""
        if not self.enabled or not self.encoder:
            return False

        sr = sample_rate or self.sample_rate
        embedding = self._embed(audio, sr)
        if embedding is None:
            return False

        self.known_voices[name] = embedding
        return True

    def identify_speaker(self, audio: Any, sample_rate: Optional[int] = None) -> Dict[str, Any]:
        """Identify speaker from audio samples."""
        if not self.enabled or not self.encoder:
            return {"label": "unknown", "confidence": 0.0}

        sr = sample_rate or self.sample_rate
        embedding = self._embed(audio, sr)
        if embedding is None:
            return {"label": "unknown", "confidence": 0.0}

        name, confidence = self._match_voice(embedding)
        return {"label": name or "unknown", "confidence": confidence}

    def _embed(self, audio: Any, sample_rate: int) -> Optional[Any]:
        try:
            wav = preprocess_wav(audio, source_sr=sample_rate)
            return self.encoder.embed_utterance(wav)
        except Exception as exc:
            logger.debug("Voice embedding failed: %s", exc)
            return None

    def _match_voice(self, embedding: Any) -> Tuple[Optional[str], float]:
        if not self.known_voices or not NUMPY_AVAILABLE:
            return None, 0.0

        best_name = None
        best_score = 0.0

        for name, ref in self.known_voices.items():
            score = float(self._cosine_similarity(embedding, ref))
            if score > best_score:
                best_score = score
                best_name = name

        if best_score >= self.match_threshold:
            return best_name, best_score

        return None, best_score

    def _cosine_similarity(self, a: Any, b: Any) -> float:
        if not NUMPY_AVAILABLE:
            return 0.0

        a = np.asarray(a)
        b = np.asarray(b)
        denom = (np.linalg.norm(a) * np.linalg.norm(b))
        if denom == 0:
            return 0.0
        return float(np.dot(a, b) / denom)


class BodyLanguageAnalyzer:
    """Body language and nonverbal cues via pose landmarks."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.enabled = config.get("enabled", True)
        self._pose = None
        self._last_landmarks = None
        self._last_timestamp = None

        if MEDIAPIPE_AVAILABLE and mp:
            self._pose = mp.solutions.pose.Pose(
                static_image_mode=False,
                model_complexity=int(config.get("model_complexity", 1)),
                enable_segmentation=False,
                min_detection_confidence=float(config.get("min_detection_confidence", 0.5)),
                min_tracking_confidence=float(config.get("min_tracking_confidence", 0.5))
            )

    def analyze(self, frame_bgr: Any) -> Dict[str, Any]:
        if not self.enabled or not self._pose:
            return {}

        frame_rgb = frame_bgr[:, :, ::-1]
        results = self._pose.process(frame_rgb)

        if not results.pose_landmarks:
            return {}

        landmarks = [
            {
                "x": lm.x,
                "y": lm.y,
                "z": lm.z,
                "visibility": lm.visibility
            }
            for lm in results.pose_landmarks.landmark
        ]

        movement = self._estimate_movement(landmarks)
        openness = self._estimate_openness(landmarks)

        return {
            "pose_landmarks": landmarks,
            "movement_intensity": movement,
            "openness": openness
        }

    def _estimate_movement(self, landmarks: List[Dict[str, float]]) -> float:
        if not NUMPY_AVAILABLE or self._last_landmarks is None:
            self._last_landmarks = landmarks
            self._last_timestamp = time.time()
            return 0.0

        current = np.array([[l["x"], l["y"], l["z"]] for l in landmarks])
        previous = np.array([[l["x"], l["y"], l["z"]] for l in self._last_landmarks])
        delta = float(np.linalg.norm(current - previous, axis=1).mean())
        self._last_landmarks = landmarks
        self._last_timestamp = time.time()
        return delta

    def _estimate_openness(self, landmarks: List[Dict[str, float]]) -> float:
        if not NUMPY_AVAILABLE:
            return 0.0

        try:
            left_wrist = landmarks[15]
            right_wrist = landmarks[16]
            left_shoulder = landmarks[11]
            right_shoulder = landmarks[12]
            wrist_distance = abs(left_wrist["x"] - right_wrist["x"])
            shoulder_distance = abs(left_shoulder["x"] - right_shoulder["x"])
            if shoulder_distance == 0:
                return 0.0
            return float(wrist_distance / shoulder_distance)
        except Exception:
            return 0.0


class PatternRecognizer:
    """Pattern recognition over recent perception events."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.window_seconds = int(config.get("window_seconds", 30))
        self.max_events = int(config.get("max_events", 500))
        self.event_buffer = deque(maxlen=self.max_events)

    def update(self, events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        now = time.time()
        for event in events:
            self.event_buffer.append({"timestamp": now, "event": event})

        return self._detect_patterns(now)

    def _detect_patterns(self, now: float) -> List[Dict[str, Any]]:
        window_start = now - self.window_seconds
        recent = [e for e in self.event_buffer if e["timestamp"] >= window_start]

        unknown_faces = [
            e for e in recent
            if e["event"].get("event_type") == "face_detected"
            and e["event"].get("label") == "unknown"
        ]

        high_motion = [
            e for e in recent
            if e["event"].get("event_type") == "body_language"
            and e["event"].get("movement_intensity", 0) >= 0.05
        ]

        patterns: List[Dict[str, Any]] = []

        if len(unknown_faces) >= 3:
            patterns.append({
                "event_type": "pattern_unknown_presence",
                "summary": "Repeated unknown faces detected",
                "confidence": min(1.0, len(unknown_faces) / 6.0),
                "count": len(unknown_faces)
            })

        if len(high_motion) >= 5:
            patterns.append({
                "event_type": "pattern_high_activity",
                "summary": "High body movement detected",
                "confidence": min(1.0, len(high_motion) / 10.0),
                "count": len(high_motion)
            })

        return patterns


class PerceptionEngine:
    """Orchestrates perception modules and emits events for VORIS."""

    def __init__(
        self,
        config: Optional[Dict[str, Any]] = None,
        event_callback: Optional[Callable[[Dict[str, Any]], None]] = None
    ):
        self.config = config or {}
        self.event_callback = event_callback

        self.enabled = self.config.get("enabled", True)
        self.frame_queue: "queue.Queue[Dict[str, Any]]" = queue.Queue()
        self.audio_queue: "queue.Queue[Dict[str, Any]]" = queue.Queue()

        self.face = FaceRecognitionModule(self.config.get("face", {}))
        self.voice = VoiceRecognitionModule(self.config.get("voice", {}))
        self.body = BodyLanguageAnalyzer(self.config.get("body_language", {}))
        self.patterns = PatternRecognizer(self.config.get("patterns", {}))

        self._running = False
        self._frame_thread = None
        self._audio_thread = None

    def start(self):
        if not self.enabled or self._running:
            return

        self._running = True
        self._frame_thread = threading.Thread(target=self._frame_loop, daemon=True)
        self._audio_thread = threading.Thread(target=self._audio_loop, daemon=True)
        self._frame_thread.start()
        self._audio_thread.start()
        logger.info("PerceptionEngine started")

    def stop(self):
        if not self._running:
            return

        self._running = False
        if self._frame_thread:
            self._frame_thread.join(timeout=2)
        if self._audio_thread:
            self._audio_thread.join(timeout=2)
        logger.info("PerceptionEngine stopped")

    def submit_frame(self, frame_bgr: Any, source: str = "camera0"):
        if not self.enabled:
            return
        self.frame_queue.put({
            "frame": frame_bgr,
            "source": source,
            "timestamp": datetime.now().isoformat()
        })

    def submit_audio(self, audio: Any, sample_rate: int, source: str = "microphone"):
        if not self.enabled:
            return
        self.audio_queue.put({
            "audio": audio,
            "sample_rate": sample_rate,
            "source": source,
            "timestamp": datetime.now().isoformat()
        })

    def _frame_loop(self):
        while self._running:
            try:
                payload = self.frame_queue.get(timeout=0.5)
            except queue.Empty:
                continue

            frame = payload["frame"]
            source = payload["source"]
            timestamp = payload["timestamp"]

            events: List[Dict[str, Any]] = []

            faces = self.face.identify_faces(frame)
            for face in faces:
                events.append({
                    "event_type": "face_detected",
                    "summary": f"Face detected ({face.get('label', 'unknown')})",
                    "label": face.get("label"),
                    "confidence": face.get("confidence", 0.0),
                    "box": face.get("box"),
                    "source": source,
                    "timestamp": timestamp
                })

            body = self.body.analyze(frame)
            if body:
                events.append({
                    "event_type": "body_language",
                    "summary": "Body language analyzed",
                    "movement_intensity": body.get("movement_intensity", 0.0),
                    "openness": body.get("openness", 0.0),
                    "source": source,
                    "timestamp": timestamp,
                    "details": body
                })

            pattern_events = self.patterns.update(events)
            for pattern in pattern_events:
                pattern.update({
                    "source": source,
                    "timestamp": timestamp
                })

            self._emit_events(events + pattern_events)

    def _audio_loop(self):
        while self._running:
            try:
                payload = self.audio_queue.get(timeout=0.5)
            except queue.Empty:
                continue

            audio = payload["audio"]
            sample_rate = payload["sample_rate"]
            source = payload["source"]
            timestamp = payload["timestamp"]

            speaker = self.voice.identify_speaker(audio, sample_rate=sample_rate)
            event = {
                "event_type": "speaker_detected",
                "summary": f"Speaker detected ({speaker.get('label', 'unknown')})",
                "label": speaker.get("label"),
                "confidence": speaker.get("confidence", 0.0),
                "source": source,
                "timestamp": timestamp
            }

            pattern_events = self.patterns.update([event])
            for pattern in pattern_events:
                pattern.update({
                    "source": source,
                    "timestamp": timestamp
                })

            self._emit_events([event] + pattern_events)

    def _emit_events(self, events: List[Dict[str, Any]]):
        if not events:
            return

        for event in events:
            if self.event_callback:
                try:
                    self.event_callback(event)
                except Exception as exc:
                    logger.debug("Perception event callback failed: %s", exc)

    def get_statistics(self) -> Dict[str, Any]:
        return {
            "enabled": self.enabled,
            "face_known_count": len(self.face.known_faces),
            "voice_known_count": len(self.voice.known_voices),
            "queue_depth": {
                "frames": self.frame_queue.qsize(),
                "audio": self.audio_queue.qsize()
            }
        }
