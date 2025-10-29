#!/usr/bin/env python3
"""
VOXCRYPT Analysis Debug Test
Test the complete analysis pipeline to debug audio and image issues
"""

import numpy as np
import librosa
import soundfile as sf
import tempfile
import os
import sys
from datetime import datetime

# Add src to path
sys.path.append('src')

from nlp_processor import NLPProcessor
from audio_processor import AudioProcessor
from vision_processor import VisionProcessor
from app_logic import VOXCRYPTAppLogic

def create_test_files():
    """Create test audio and image files"""
    
    # Create test audio file
    duration = 2.0
    sr = 16000
    t = np.linspace(0, duration, int(sr * duration))
    
    # Create a simple test audio
    test_audio = np.sin(2 * np.pi * 200 * t) * 0.5
    test_audio += np.sin(2 * np.pi * 400 * t) * 0.3
    test_audio += np.random.normal(0, 0.05, len(t))
    
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
        sf.write(f.name, test_audio, sr)
        audio_file = f.name
    
    # Create test image file (simple numpy array as image)
    test_image = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
    
    with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as f:
        from PIL import Image
        img = Image.fromarray(test_image)
        img.save(f.name)
        image_file = f.name
    
    return audio_file, image_file

def test_complete_analysis():
    """Test the complete analysis pipeline"""
    
    print("VOXCRYPT Complete Analysis Debug Test")
    print("=" * 50)
    
    # Initialize processors
    print("Initializing processors...")
    nlp_processor = NLPProcessor()
    audio_processor = AudioProcessor()
    vision_processor = VisionProcessor()
    app_logic = VOXCRYPTAppLogic()
    
    # Test text
    test_text = "URGENT: Your account has been suspended. Click here to verify immediately!"
    
    # Create test files
    print("Creating test files...")
    audio_file, image_file = create_test_files()
    
    try:
        # Test text analysis
        print("\n1. Testing Text Analysis...")
        text_risk_score, found_keywords = nlp_processor.analyze_text_risk(test_text)
        text_embedding = nlp_processor.get_text_embedding(test_text)
        
        print(f"   Text Risk Score: {text_risk_score}")
        print(f"   Found Keywords: {len(found_keywords)}")
        print(f"   Text Embedding Shape: {text_embedding.shape}")
        
        # Test audio analysis
        print("\n2. Testing Audio Analysis...")
        audio_scores = audio_processor.analyze_audio(audio_file)
        print(f"   Audio Scores: {audio_scores}")
        
        # Test image analysis
        print("\n3. Testing Image Analysis...")
        image_scores = vision_processor.analyze_image(image_file)
        print(f"   Image Scores: {image_scores}")
        
        # Test complete analysis
        print("\n4. Testing Complete Analysis...")
        
        # Prepare text analysis data
        text_analysis = {
            'risk_score': text_risk_score,
            'found_keywords': found_keywords,
            'sentiment_positive': text_embedding[0],
            'sentiment_negative': text_embedding[1], 
            'sentiment_neutral': text_embedding[2],
            'text_length': len(test_text),
            'word_count': len(test_text.split()),
            'urgency_count': sum(1 for word in test_text.lower().split() if word in ['urgent', 'asap', 'immediately', 'emergency', 'critical'])
        }
        
        # Calculate fraud probability
        fraud_analysis = app_logic.calculate_fraud_probability(
            text_analysis, audio_scores, image_scores
        )
        
        print(f"   Fraud Probability: {fraud_analysis['fraud_probability']}")
        print(f"   Risk Level: {fraud_analysis['risk_level']}")
        print(f"   Fraud Type: {fraud_analysis['fraud_type']}")
        
        # Test the complete results structure
        print("\n5. Testing Complete Results Structure...")
        
        complete_results = {
            'text_analysis': text_analysis,
            'audio_analysis': audio_scores,
            'image_analysis': image_scores,
            'fraud_analysis': fraud_analysis,
            'fraud_probability': fraud_analysis['fraud_probability'],
            'risk_level': fraud_analysis['risk_level'],
            'fraud_type': fraud_analysis['fraud_type'],
            'confidence': fraud_analysis['confidence'],
            'recommendations': fraud_analysis['recommendations'],
            'blockchain_hash': fraud_analysis['blockchain_hash'],
            'analysis_id': fraud_analysis['analysis_id'],
            'timestamp': datetime.now().isoformat(),
            'risk_factors': fraud_analysis['risk_factors']
        }
        
        print("   Complete Results Keys:")
        for key in complete_results.keys():
            print(f"     - {key}")
        
        print("\n   Audio Analysis in Results:")
        print(f"     - {complete_results.get('audio_analysis', 'MISSING')}")
        
        print("\n   Image Analysis in Results:")
        print(f"     - {complete_results.get('image_analysis', 'MISSING')}")
        
        print("\n   Risk Factors in Results:")
        risk_factors = complete_results.get('risk_factors', {})
        print(f"     - Keys: {list(risk_factors.keys()) if risk_factors else 'MISSING'}")
        
        if risk_factors:
            print("     - Audio Analysis in Risk Factors:")
            print(f"       - {risk_factors.get('audio_analysis', 'MISSING')}")
            print("     - Image Analysis in Risk Factors:")
            print(f"       - {risk_factors.get('image_analysis', 'MISSING')}")
        
        print("\n✅ All tests completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Cleanup
        print(f"\nCleaning up test files...")
        try:
            os.unlink(audio_file)
            os.unlink(image_file)
        except:
            pass
        print("Cleanup completed!")

if __name__ == "__main__":
    test_complete_analysis()
