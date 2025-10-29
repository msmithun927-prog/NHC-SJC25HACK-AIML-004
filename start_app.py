#!/usr/bin/env python3
"""
VOXCRYPT Startup Script
Starts the Streamlit application without email prompts
"""

import subprocess
import sys
import os

def main():
    print("Starting VOXCRYPT Multimodal Fraud Detector...")
    print("The application will open in your browser at: http://localhost:8501")
    print("Press Ctrl+C to stop the application")
    print()
    
    # Set environment variable to skip email collection
    os.environ['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'
    
    try:
        # Start Streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port=8501",
            "--server.headless=true",
            "--browser.gatherUsageStats=false"
        ])
    except KeyboardInterrupt:
        print("\nVOXCRYPT application stopped.")
    except Exception as e:
        print(f"Error starting application: {e}")

if __name__ == "__main__":
    main()
