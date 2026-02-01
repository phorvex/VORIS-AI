"""
Extended API endpoints for full VORIS functionality.
Add these routes to the existing api_server.py FastAPI app.
"""

def add_extended_endpoints(app, core):
    """Add VORIS system endpoints to the FastAPI app."""
    from fastapi import HTTPException, Dict, Any
    import logging
    
    logger = logging.getLogger(__name__)
    
    @app.get("/voris/status")
    def voris_status():
        """Get full VORIS system status and capabilities."""
        try:
            status = core.get_status()
            return {
                "system": status,
                "llm_available": core.llm and core.llm.is_available(),
                "llm_model": core.llm.model if core.llm else None,
                "features": {
                    "system_monitoring": True,
                    "diagnostics": True,
                    "timeline": True,
                    "calculations": True,
                    "voice": getattr(core, 'voice', None) is not None,
                    "media": getattr(core, 'media', None) is not None,
                }
            }
        except Exception as e:
            logger.error(f"Status failed: {e}")
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.get("/voris/diagnostics")
    def voris_diagnostics():
        """Run full system diagnostics."""
        try:
            issues = core.troubleshooter.run_diagnostics()
            return {
                "success": True,
                "issue_count": len(issues),
                "issues": [
                    {
                        "type": str(i.issue_type),
                        "severity": str(i.severity),
                        "description": i.description,
                        "component": i.affected_component,
                    }
                    for i in issues[:20]
                ]
            }
        except Exception as e:
            logger.error(f"Diagnostics failed: {e}")
            return {"success": False, "error": str(e)}
    
    @app.get("/voris/timeline")
    def voris_timeline(limit: int = 50):
        """Get VORIS timeline events."""
        try:
            events = core.timeline.get_events(limit=limit)
            return {
                "events": [
                    {
                        "timestamp": str(e.timestamp),
                        "type": e.event_type,
                        "category": e.category,
                        "description": e.description,
                        "severity": e.severity,
                    }
                    for e in events
                ]
            }
        except Exception as e:
            logger.error(f"Timeline failed: {e}")
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post("/voris/command")
    def voris_command(req: Dict[str, Any]):
        """Process natural language command through VORIS core."""
        try:
            text = (req or {}).get("text", "")
            if not text:
                raise HTTPException(status_code=400, detail="text required")
            
            result = core.process_text_command(str(text))
            return {"success": True, "result": result}
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Command failed: {e}")
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post("/voris/calculate")
    def voris_calculate(req: Dict[str, Any]):
        """Perform calculation using VORIS calculator."""
        try:
            expr = (req or {}).get("expression", "")
            if not expr:
                raise HTTPException(status_code=400, detail="expression required")
            
            result = core.calculator.calculate(str(expr))
            return {"expression": expr, "result": result, "success": True}
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Calculate failed: {e}")
            return {"expression": expr, "error": str(e), "success": False}
    
    @app.get("/voris/info")
    def voris_info():
        """Get VORIS system information and capabilities."""
        return {
            "name": "VORIS",
            "description": "Versatile Offline Responsive Intelligence System",
            "version": "1.0.0",
            "capabilities": [
                "System monitoring and diagnostics",
                "Natural language understanding",
                "Timeline event tracking",
                "Complex calculations",
                "Perception and analysis",
                "Self-repair and troubleshooting",
                "Media playback control",
                "Voice interface",
                "Cross-platform API access",
            ],
            "endpoints": {
                "/voris/status": "Full system status",
                "/voris/diagnostics": "Run diagnostics",
                "/voris/timeline": "Event timeline",
                "/voris/command": "Execute commands",
                "/voris/calculate": "Perform calculations",
                "/chat": "Chat with LLM (if available)",
                "/llm/models": "Available LLM models",
                "/llm/pull": "Download LLM models",
            }
        }
