#!/usr/bin/env python3
"""
Patch to extend api_server.py with VORIS endpoints.
This adds full VORIS capabilities to the API.
"""

import sys
import os

# Read the current api_server.py
with open(os.path.join(os.path.dirname(__file__), 'api_server.py'), 'r') as f:
    content = f.read()

# Find where to insert the extended endpoints
insert_point = content.rfind('return app')

if insert_point == -1:
    print("Could not find insertion point in api_server.py")
    sys.exit(1)

# Extended endpoints code to insert before "return app"
extended_code = '''
        # VORIS System Endpoints
        @app.get("/voris/info")
        def voris_info():
            """Get VORIS system information."""
            return {
                "name": "VORIS",
                "description": "Versatile Offline Responsive Intelligence System",
                "version": "1.0.0",
                "capabilities": [
                    "System monitoring", "Diagnostics", "Timeline tracking",
                    "Calculations", "Perception", "Self-repair",
                    "Media control", "Voice interface", "Cross-platform API"
                ]
            }

        @app.get("/voris/status")
        def voris_status():
            """Get full system status."""
            try:
                return self.core.get_status()
            except Exception as e:
                logger.error(f"Status failed: {e}")
                return {"error": str(e)}

        @app.get("/voris/diagnostics")
        def voris_diagnostics():
            """Run diagnostics."""
            try:
                issues = self.core.troubleshooter.run_diagnostics()
                return {"issues": len(issues)}
            except Exception as e:
                logger.error(f"Diagnostics failed: {e}")
                return {"error": str(e)}

        @app.get("/voris/timeline")
        def voris_timeline(limit: int = 50):
            """Get timeline events."""
            try:
                events = self.core.timeline.get_events(limit=limit)
                return {"events": len(events)}
            except Exception as e:
                return {"error": str(e)}

        @app.post("/voris/command")
        def voris_command(req: CommandRequest):
            """Execute VORIS command."""
            try:
                result = self.core.process_text_command(req.text)
                return {"result": result}
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))

        @app.post("/voris/calculate")
        def voris_calculate(req: Dict[str, Any]):
            """Perform calculation."""
            try:
                expr = (req or {}).get("expression", "")
                if not expr:
                    raise HTTPException(status_code=400, detail="expression required")
                result = self.core.calculator.calculate(str(expr))
                return {"expression": expr, "result": result}
            except Exception as e:
                return {"error": str(e)}

'''

# Insert the code
new_content = content[:insert_point] + extended_code + content[insert_point:]

# Write back
with open(os.path.join(os.path.dirname(__file__), 'api_server.py'), 'w') as f:
    f.write(new_content)

print("Extended api_server.py with VORIS endpoints")
