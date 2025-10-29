#!/usr/bin/env python3
"""
Quick test for VOXCRYPT analysis
"""

import sys
sys.path.append('src')

# Test imports
try:
    from nlp_processor import NLPProcessor
    print("✓ NLP Processor imported")
except Exception as e:
    print(f"✗ NLP Processor import failed: {e}")

try:
    from audio_processor import AudioProcessor
    print("✓ Audio Processor imported")
except Exception as e:
    print(f"✗ Audio Processor import failed: {e}")

try:
    from vision_processor import VisionProcessor
    print("✓ Vision Processor imported")
except Exception as e:
    print(f"✗ Vision Processor import failed: {e}")

try:
    from app_logic import AppLogic
    print("✓ App Logic imported")
except Exception as e:
    print(f"✗ App Logic import failed: {e}")

# Test basic functionality
try:
    nlp = NLPProcessor()
    text_risk, keywords = nlp.analyze_text_risk("URGENT: Click here now!")
    print(f"✓ Text analysis works: risk={text_risk:.3f}, keywords={len(keywords)}")
except Exception as e:
    print(f"✗ Text analysis failed: {e}")

print("\nTest completed!")
