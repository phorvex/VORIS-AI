#!/usr/bin/env python3
"""
VORIS - Full System Interface Update
Adds VORIS core capabilities to the API server
"""

import os
import sys

file_path = os.path.join(os.path.dirname(__file__), 'src', 'api_server.py')

with open(file_path, 'r') as f:
    content = f.read()

# Find the return app line
return_app_idx = content.rfind('return app')

if return_app_idx == -1:
    print("ERROR: Could not find 'return app' in api_server.py")
    sys.exit(1)

# New VORIS endpoints
voris_endpoints = '''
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
                status = self.core.get_status()
                return {
                    "system_status": status,
                    "llm_enabled": bool(self.core.llm and self.core.llm.is_available()),
                    "llm_model": self.core.llm.model if (self.core.llm and self.core.llm.enabled) else None,
                }
            except Exception as e:
                logger.error(f"Status error: {e}")
                return {"error": str(e)}

        @app.get("/voris/diagnostics")
        def voris_diagnostics():
            """Run VORIS system diagnostics."""
            try:
                issues = self.core.troubleshooter.run_diagnostics()
                return {
                    "diagnostic_complete": True,
                    "issue_count": len(issues),
                    "issues": [
                        {"type": str(i.issue_type), "severity": str(i.severity), "desc": i.description}
                        for i in issues[:10]
                    ]
                }
            except Exception as e:
                logger.error(f"Diagnostics error: {e}")
                return {"error": str(e)}

        @app.get("/voris/timeline")
        def voris_timeline(limit: int = 50):
            """Get VORIS event timeline."""
            try:
                events = self.core.timeline.get_events(limit=min(limit, 200))
                return {
                    "events": [
                        {"time": str(e.timestamp), "type": e.event_type, "desc": e.description}
                        for e in events
                    ]
                }
            except Exception as e:
                logger.error(f"Timeline error: {e}")
                return {"error": str(e)}

        @app.post("/voris/command")
        def voris_command(req: CommandRequest):
            """Execute natural language command through VORIS."""
            try:
                result = self.core.process_text_command(req.text)
                return {"result": result, "success": True}
            except Exception as e:
                logger.error(f"Command error: {e}")
                raise HTTPException(status_code=500, detail=str(e))

        @app.post("/voris/calculate")
        def voris_calculate(req: Dict[str, Any]):
            """Perform mathematical calculation."""
            try:
                expr = (req or {}).get("expression", "")
                if not expr:
                    raise HTTPException(status_code=400, detail="expression required")
                result = self.core.calculator.calculate(str(expr))
                return {"expression": expr, "result": result}
            except Exception as e:
                logger.error(f"Calculate error: {e}")
                return {"error": str(e)}

'''

# Insert before "return app"
new_content = content[:return_app_idx] + voris_endpoints + "        " + content[return_app_idx:]

with open(file_path, 'w') as f:
    f.write(new_content)

print(f"✓ Updated {file_path} with VORIS system endpoints")
