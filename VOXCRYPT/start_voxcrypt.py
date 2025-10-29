#!/usr/bin/env python3
"""
VOXCRYPT Startup Script
Bypasses Streamlit email prompt and starts the application
"""

import subprocess
import sys
import os

def start_voxcrypt():
    """Start VOXCRYPT Streamlit application"""
    print("🚀 Starting VOXCRYPT - Multimodal Banking Fraud Detection")
    print("=" * 60)
    
    # Change to the correct directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    print(f"📁 Working directory: {os.getcwd()}")
    print("🔧 Starting Streamlit server...")
    print("🌐 Application will be available at: http://localhost:8501")
    print("=" * 60)
    
    try:
        # Start Streamlit with email prompt bypassed
        cmd = [
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port=8501",
            "--browser.gatherUsageStats=false",
            "--server.headless=true"
        ]
        
        # Run the command
        subprocess.run(cmd, check=True)
        
    except KeyboardInterrupt:
        print("\n🛑 VOXCRYPT stopped by user")
    except Exception as e:
        print(f"❌ Error starting VOXCRYPT: {e}")
        return False
    
    return True

if __name__ == "__main__":
    start_voxcrypt()
