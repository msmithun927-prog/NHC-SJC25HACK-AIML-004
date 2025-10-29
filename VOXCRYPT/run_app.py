#!/usr/bin/env python3
"""
VOXCRYPT Auto-start Script
Automatically starts Streamlit without email prompt
"""

import subprocess
import sys
import os
import time

def main():
    print("🚀 Starting VOXCRYPT...")
    
    # Change to the VOXCRYPT directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Start Streamlit with all the right flags
    cmd = [
        sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
        "--server.port=8501",
        "--browser.gatherUsageStats=false",
        "--server.headless=true",
        "--server.runOnSave=true"
    ]
    
    print("🌐 Starting server at http://localhost:8501")
    print("📱 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        print("\n🛑 VOXCRYPT stopped")

if __name__ == "__main__":
    main()
