#!/usr/bin/env python3
"""
Backend server runner for Drum Overlay System
"""

import sys
import os
from pathlib import Path

# Add the backend directory to the Python path
backend_dir = Path(__file__).parent / "drum-overlay-system" / "backend"
sys.path.insert(0, str(backend_dir))

# Change to the backend directory
os.chdir(backend_dir)

# Import and run the FastAPI app
from main import app

if __name__ == "__main__":
    import uvicorn
    print("Starting Drum Overlay System Backend Server...")
    print("Server will be available at: http://127.0.0.1:8000")
    print("Press CTRL+C to stop the server")
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)