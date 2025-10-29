#!/usr/bin/env python3
"""
VOXCRYPT Simple Startup Script
Quick setup and launch script for the VOXCRYPT system
"""

import os
import sys
import subprocess

def main():
    print("VOXCRYPT - Multimodal Fraud Detector")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('streamlit_app.py'):
        print("ERROR: streamlit_app.py not found. Please run from VOXCRYPT directory.")
        return
    
    print("Starting VOXCRYPT Streamlit application...")
    print("The application will open in your browser at: http://localhost:8501")
    print("Press Ctrl+C to stop the application")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port=8501",
            "--server.address=0.0.0.0"
        ])
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Error starting Streamlit: {e}")
        print("Make sure Streamlit is installed: pip install streamlit")
    except KeyboardInterrupt:
        print("\nVOXCRYPT application stopped.")

if __name__ == "__main__":
    main()

