#!/usr/bin/env python3
"""
Simple VOXCRYPT Starter - Bypasses all prompts
"""

import subprocess
import sys
import os
import time

def main():
    print("Starting VOXCRYPT...")
    print("=" * 50)
    
    # Change to VOXCRYPT directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    print(f"Working directory: {os.getcwd()}")
    print("Starting Streamlit server...")
    print("Application will be available at: http://localhost:8501")
    print("=" * 50)
    
    try:
        # Start Streamlit with all the right flags to bypass prompts
        cmd = [
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port=8501",
            "--browser.gatherUsageStats=false",
            "--server.headless=true",
            "--server.runOnSave=true",
            "--global.developmentMode=false"
        ]
        
        print("Starting server...")
        subprocess.run(cmd, check=True)
        
    except KeyboardInterrupt:
        print("\nVOXCRYPT stopped by user")
    except Exception as e:
        print(f"Error starting VOXCRYPT: {e}")
        return False
    
    return True

if __name__ == "__main__":
    main()
