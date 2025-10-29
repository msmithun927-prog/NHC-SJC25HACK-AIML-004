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
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def check_installation():
    """Check if all required packages are installed"""
    print("🔍 Checking installation...")
    
    required_packages = [
        'streamlit',
        'transformers',
        'torch',
        'librosa',
        'opencv-python',
        'plotly',
        'pandas',
        'numpy'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        return False
    else:
        print("\n✅ All packages installed successfully!")
        return True

def start_streamlit():
    """Start the Streamlit application"""
    print("🚀 Starting VOXCRYPT Streamlit application...")
    print("🌐 The application will open in your browser at: http://localhost:8501")
    print("Press Ctrl+C to stop the application")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port=8501",
            "--server.address=0.0.0.0"
        ])
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting Streamlit: {e}")
    except KeyboardInterrupt:
        print("\n👋 VOXCRYPT application stopped.")

def test_system():
    """Test the VOXCRYPT system"""
    print("🧪 Testing VOXCRYPT system...")
    
    try:
        # Test imports
        sys.path.append('src')
        from nlp_processor import NLPProcessor
        from audio_processor import AudioProcessor
        from vision_processor import VisionProcessor
        from app_logic import VOXCRYPTAppLogic
        
        print("✅ All modules imported successfully")
        
        # Test basic functionality
        nlp = NLPProcessor()
        text_risk, keywords = nlp.analyze_text_risk("URGENT: Your account has been suspended!")
        print(f"✅ Text analysis working: Risk score = {text_risk:.3f}")
        
        app_logic = VOXCRYPTAppLogic()
        print("✅ App logic initialized successfully")
        
        print("🎉 VOXCRYPT system test passed!")
        return True
        
    except Exception as e:
        print(f"❌ System test failed: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="VOXCRYPT Startup Script")
    parser.add_argument("--install", action="store_true", help="Install dependencies")
    parser.add_argument("--test", action="store_true", help="Test system functionality")
    parser.add_argument("--check", action="store_true", help="Check installation")
    parser.add_argument("--run", action="store_true", help="Run the application")
    
    args = parser.parse_args()
    
    print("VOXCRYPT - Multimodal Fraud Detector")
    print("=" * 50)
    
    if args.install:
        if not install_requirements():
            return
    
    if args.check:
        if not check_installation():
            print("\n💡 Run with --install to install missing packages")
            return
    
    if args.test:
        if not test_system():
            return
    
    if args.run or (not any([args.install, args.test, args.check])):
        # Check installation first
        if not check_installation():
            print("\n💡 Installing missing packages...")
            if not install_requirements():
                print("❌ Failed to install dependencies. Please install manually.")
                return
        
        # Test system
        if not test_system():
            print("❌ System test failed. Please check the installation.")
            return
        
        # Start application
        start_streamlit()

if __name__ == "__main__":
    main()
