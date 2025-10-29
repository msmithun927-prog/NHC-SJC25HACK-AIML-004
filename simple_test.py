#!/usr/bin/env python3
"""
Simple test for VOXCRYPT analysis
"""

import sys
sys.path.append('src')

# Test imports
try:
    from nlp_processor import NLPProcessor
    print("SUCCESS: NLP Processor imported")
except Exception as e:
    print(f"ERROR: NLP Processor import failed: {e}")

try:
    from audio_processor import AudioProcessor
    print("SUCCESS: Audio Processor imported")
except Exception as e:
    print(f"ERROR: Audio Processor import failed: {e}")

try:
    from vision_processor import VisionProcessor
    print("SUCCESS: Vision Processor imported")
except Exception as e:
    print(f"ERROR: Vision Processor import failed: {e}")

try:
    from app_logic import AppLogic
    print("SUCCESS: App Logic imported")
except Exception as e:
    print(f"ERROR: App Logic import failed: {e}")

# Test basic functionality
try:
    nlp = NLPProcessor()
    text_risk, keywords = nlp.analyze_text_risk("URGENT: Click here now!")
    print(f"SUCCESS: Text analysis works: risk={text_risk:.3f}, keywords={len(keywords)}")
except Exception as e:
    print(f"ERROR: Text analysis failed: {e}")

print("\nTest completed!")

