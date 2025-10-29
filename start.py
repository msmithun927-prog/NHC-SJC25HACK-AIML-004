#!/usr/bin/env python3
"""
VOXCRYPT Startup Script
Quick setup and launch script for the VOXCRYPT system
"""

import os
import sys
import subprocess
import argparse

def install_requirements():
    """Install required packages"""
    print("Installing VOXCRYPT dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("SUCCESS: Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Error installing dependencies: {e}")
        return False

def generate_sample_data():
    """Generate sample data"""
    print("Generating sample data...")
    try:
        os.chdir("src")
        subprocess.check_call([sys.executable, "generate_data.py"])
        os.chdir("..")
        print("SUCCESS: Sample data generated successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Error generating sample data: {e}")
        return False

def train_models():
    """Train all models"""
    print("Training VOXCRYPT models...")
    try:
        os.chdir("src")
        subprocess.check_call([sys.executable, "main_app.py", "--train"])
        os.chdir("..")
        print("SUCCESS: Models trained successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Error training models: {e}")
        return False

def start_server():
    """Start the VOXCRYPT server"""
    print("Starting VOXCRYPT server...")
    print("Web interface: http://localhost:5000")
    print("API endpoints: http://localhost:5000/api/")
    print("Press Ctrl+C to stop the server")
    try:
        os.chdir("src")
        subprocess.check_call([sys.executable, "main_app.py"])
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Error starting server: {e}")
    except KeyboardInterrupt:
        print("\nVOXCRYPT server stopped.")

def main():
    parser = argparse.ArgumentParser(description="VOXCRYPT Startup Script")
    parser.add_argument("--install", action="store_true", help="Install dependencies")
    parser.add_argument("--data", action="store_true", help="Generate sample data")
    parser.add_argument("--train", action="store_true", help="Train models")
    parser.add_argument("--server", action="store_true", help="Start server")
    parser.add_argument("--setup", action="store_true", help="Full setup (install + data + train)")
    
    args = parser.parse_args()
    
    print("VOXCRYPT - Multimodal Banking Fraud Detection System")
    print("=" * 60)
    
    if args.setup or args.install:
        if not install_requirements():
            return
    
    if args.setup or args.data:
        if not generate_sample_data():
            return
    
    if args.setup or args.train:
        if not train_models():
            return
    
    if args.server or (not any([args.install, args.data, args.train, args.setup])):
        start_server()

if __name__ == "__main__":
    main()
