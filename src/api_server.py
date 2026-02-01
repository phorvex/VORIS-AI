"""
VORIS - API Server
Provides REST endpoints for cross-platform access (web/mobile/desktop).
"""

import logging
import threading
import time
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)

try:
    from fastapi import FastAPI, HTTPException
    from fastapi.middleware.cors import CORSMiddleware
    from pydantic import BaseModel
    import uvicorn
    FASTAPI_AVAILABLE = True
except ImportError:
    FASTAPI_AVAILABLE = False

    class BaseModel:  # type: ignore
        pass


class CommandRequest(BaseModel):
    text: str


class MediaRequest(BaseModel):
    source: str


class SeekRequest(BaseModel):
    seconds: float


class VolumeRequest(BaseModel):
    volume: int


class ChatRequest(BaseModel):
    message: str
    context: Optional[str] = None
    model: Optional[str] = None


class APIServer:
    """API server wrapper with background thread support."""

    def __init__(self, core, host: str = "0.0.0.0", port: int = 8080, enabled: bool = True):
        self.core = core
        self.host = host
        self.port = port
        self.enabled = enabled
        self._thread: Optional[threading.Thread] = None
        self._server = None
        self._app: Optional[Any] = None

    def start(self):
        if not self.enabled or not FASTAPI_AVAILABLE:
            if not FASTAPI_AVAILABLE:
                logger.warning("FastAPI not available; API server disabled")
            return
        if self._thread and self._thread.is_alive():
            return

        self._app = self._create_app()

        config = uvicorn.Config(self._app, host=self.host, port=self.port, log_level="info")
        self._server = uvicorn.Server(config)

        def _run():
            logger.info("API server starting on %s:%s", self.host, self.port)
            self._server.run()

        self._thread = threading.Thread(target=_run, daemon=True)
        self._thread.start()

    def stop(self):
        if self._server:
            self._server.should_exit = True
        if self._thread:
            self._thread.join(timeout=2)

    def _create_app(self):
        app = FastAPI(title="VORIS API")

        app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

        @app.get("/health")
        def health():
            return {"status": "healthy", "version": self.core.VERSION}

        @app.get("/stats")
        def stats():
            return self.core.get_statistics()

        @app.post("/command")
        def command(req: CommandRequest):
            response = self.core.process_text_command(req.text)
            return {"success": True, "result": response}

        @app.post("/media/play")
        def media_play(req: MediaRequest):
            if not self.core.media or not self.core.media.enabled:
                raise HTTPException(status_code=400, detail="Media player not enabled")
            if not self.core.media.is_valid_source(req.source):
                raise HTTPException(status_code=400, detail="Invalid media source")
            ok = self.core.media.play(req.source)
            if not ok:
                raise HTTPException(status_code=500, detail="Playback failed")
            return {"status": "playing"}

        @app.post("/media/pause")
        def media_pause():
            if not self.core.media:
                raise HTTPException(status_code=400, detail="Media player not enabled")
            return {"status": "paused" if self.core.media.pause() else "unavailable"}

        @app.post("/media/stop")
        def media_stop():
            if not self.core.media:
                raise HTTPException(status_code=400, detail="Media player not enabled")
            return {"status": "stopped" if self.core.media.stop() else "unavailable"}

        @app.post("/media/seek")
        def media_seek(req: SeekRequest):
            if not self.core.media:
                raise HTTPException(status_code=400, detail="Media player not enabled")
            return {"status": "ok" if self.core.media.seek(req.seconds) else "unavailable"}

        @app.post("/media/volume")
        def media_volume(req: VolumeRequest):
            if not self.core.media:
                raise HTTPException(status_code=400, detail="Media player not enabled")
            return {"status": "ok" if self.core.media.set_volume(req.volume) else "unavailable"}

        @app.post("/chat")
        def chat(req: ChatRequest):
            """Chat with LLM for natural conversation."""
            if not self.core.llm or not self.core.llm.is_available():
                raise HTTPException(status_code=503, detail="LLM not available")

            if req.model and not self.core.llm.model_exists(req.model):
                raise HTTPException(status_code=400, detail=f"Model not found: {req.model}")
            
            response = self.core.llm.chat(req.message, system_context=req.context, model=req.model)
            if not response:
                detail = getattr(self.core.llm, "last_error", None) or "LLM generation failed"
                raise HTTPException(status_code=500, detail=detail)
            
            return {"response": response, "model": self.core.llm.model}

        @app.get("/llm/status")
        def llm_status():
            """Get LLM engine status."""
            if not self.core.llm:
                return {"available": False, "model": None}
            return {
                "available": self.core.llm.is_available(),
                "model": self.core.llm.model,
                "host": self.core.llm.host,
                "port": self.core.llm.port
            }

        @app.get("/llm/models")
        def llm_models():
            """List available LLM models from Ollama."""
            if not self.core.llm or not self.core.llm.is_available():
                raise HTTPException(status_code=503, detail="LLM not available")
            return {"models": self.core.llm.list_models()}

        @app.post("/llm/pull")
        def llm_pull(req: Dict[str, Any]):
            """Download a model via Ollama."""
            if not self.core.llm or not self.core.llm.is_available():
                raise HTTPException(status_code=503, detail="LLM not available")
            model = (req or {}).get("model")
            if not model:
                raise HTTPException(status_code=400, detail="Model name required")
            def _pull():
                self.core.llm.pull_model(str(model))
            threading.Thread(target=_pull, daemon=True).start()
            return {"success": True, "status": "download_started", "model": str(model)}

        
        # VORIS System Endpoints - Full capabilities
        @app.get("/voris/info")
        def voris_info():
            """VORIS system information and capabilities."""
            return {
                "name": "VORIS",
                "description": "Versatile Offline Responsive Intelligence System",
                "version": "1.0.0",
                "status": "operational",
                "features": [
                    "System monitoring & diagnostics",
                    "Event timeline tracking",
                    "Complex calculations",
                    "Perception & analysis",
                    "Self-repair & troubleshooting",
                    "Media playback control",
                    "Voice interface",
                    "AI chat (if LLM available)",
                    "Cross-platform API access",
                ]
            }

        @app.get("/voris/status")
        def voris_status():
            """Get complete VORIS system status."""
            try:
                # Get system statistics
                stats = self.core.get_statistics()
                return {
                    "status": "operational",
                    "system_stats": stats,
                    "llm_enabled": bool(self.core.llm and self.core.llm.enabled),
                    "llm_model": self.core.llm.model if (self.core.llm and self.core.llm.enabled) else None,
                    "uptime_seconds": int(time.time() - self.core.start_time) if self.core.start_time and isinstance(self.core.start_time, (int, float)) else 0,
                }
            except Exception as e:
                logger.error(f"Status error: {e}")
                return {"error": str(e), "status": "error"}

        @app.get("/voris/diagnostics")
        def voris_diagnostics():
            """Run VORIS system diagnostics."""
            try:
                # Get status as diagnostics
                status_text = self.core._cmd_status()
                
                # Try to get system monitor status
                monitor_status = self.core.system_monitor.get_status_summary()
                
                return {
                    "diagnostic_complete": True,
                    "status_text": status_text,
                    "cpu_usage": monitor_status.get("cpu", {}).get("usage_percent", 0),
                    "memory_usage": monitor_status.get("memory", {}).get("used_percent", 0),
                    "alerts": monitor_status.get("alerts", []),
                }
            except Exception as e:
                logger.error(f"Diagnostics error: {e}")
                return {"error": str(e), "diagnostic_complete": False}

        @app.get("/voris/timeline")
        def voris_timeline(limit: int = 50):
            """Get VORIS event timeline."""
            try:
                events = self.core.timeline.get_events(limit=min(limit, 200))
                return {
                    "event_count": len(events),
                    "events": [
                        {"time": str(e.timestamp), "type": e.event_type, "description": e.description}
                        for e in events
                    ]
                }
            except Exception as e:
                logger.error(f"Timeline error: {e}")
                return {"error": str(e), "event_count": 0, "events": []}

        @app.post("/voris/command")
        def voris_command(req: CommandRequest):
            """Execute natural language command through VORIS."""
            try:
                result = self.core.process_text_command(req.text)
                return {"result": result, "success": True}
            except Exception as e:
                logger.error(f"Command error: {e}")
                return {"error": str(e), "success": False}

        @app.post("/voris/calculate")
        def voris_calculate(req: Dict[str, Any]):
            """Perform mathematical calculation."""
            try:
                expr = (req or {}).get("expression", "")
                if not expr:
                    return {"error": "expression required", "expression": ""}
                result = self.core.calculator.calculate(str(expr))
                return {"expression": expr, "result": result}
            except Exception as e:
                logger.error(f"Calculate error: {e}")
                return {"error": str(e), "expression": expr}

        return app
