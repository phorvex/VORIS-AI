#!/usr/bin/env python3
import os
import sys
import time
import logging

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from voris_core import VORISCore
from api_server import APIServer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    logger.info("Starting VORIS backend with API server...")
    
    # Initialize VORIS core
    voris = VORISCore()
    voris.start()
    
    logger.info("VORIS core started, initializing API server...")
    
    # Start API server
    api_server = APIServer(core=voris, host="0.0.0.0", port=8000, enabled=True)
    api_server.start()
    
    logger.info("API server started on http://0.0.0.0:8000")
    logger.info("Backend is ready!")
    
    # Keep running
    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        logger.info("Shutting down...")
        api_server.stop()


if __name__ == "__main__":
    main()
