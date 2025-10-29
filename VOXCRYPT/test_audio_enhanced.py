#!/usr/bin/env python3
"""
VOXCRYPT Enhanced Audio Processing Test
Test the advanced voice stress and spoofing detection algorithms
"""

import numpy as np
import librosa
import soundfile as sf
import tempfile
import os
import sys

# Add src to path
sys.path.append('src')

from audio_processor import AudioProcessor

def create_test_audio_files():
    """Create test audio files with different characteristics"""
    
    # Test 1: Normal voice (low stress, low spoofing)
    duration = 3.0
    sr = 16000
    t = np.linspace(0, duration, int(sr * duration))
    
    # Normal voice with slight variation
    normal_voice = np.sin(2 * np.pi * 200 * t) * 0.5  # 200Hz fundamental
    normal_voice += np.sin(2 * np.pi * 400 * t) * 0.3  # First harmonic
    normal_voice += np.sin(2 * np.pi * 600 * t) * 0.2  # Second harmonic
    normal_voice += np.random.normal(0, 0.05, len(t))  # Natural noise
    
    # Test 2: Stressed voice (high stress, low spoofing)
    stressed_voice = np.sin(2 * np.pi * 250 * t) * 0.6  # Higher pitch
    stressed_voice += np.sin(2 * np.pi * 500 * t) * 0.4
    stressed_voice += np.sin(2 * np.pi * 750 * t) * 0.3
    # Add jitter and shimmer
    for i in range(0, len(stressed_voice), 1000):
        if i + 1000 < len(stressed_voice):
            stressed_voice[i:i+1000] *= np.random.uniform(0.8, 1.2)
    stressed_voice += np.random.normal(0, 0.1, len(t))  # More noise
    
    # Test 3: Synthetic voice (low stress, high spoofing)
    synthetic_voice = np.sin(2 * np.pi * 200 * t) * 0.7  # Very regular
    synthetic_voice += np.sin(2 * np.pi * 400 * t) * 0.5
    synthetic_voice += np.sin(2 * np.pi * 600 * t) * 0.3
    synthetic_voice += np.sin(2 * np.pi * 800 * t) * 0.2
    # Very regular pattern - no natural variation
    synthetic_voice += np.random.normal(0, 0.02, len(t))  # Very little noise
    
    # Test 4: Stressed + Synthetic voice (high stress, high spoofing)
    stressed_synthetic = np.sin(2 * np.pi * 300 * t) * 0.8
    stressed_synthetic += np.sin(2 * np.pi * 600 * t) * 0.6
    stressed_synthetic += np.sin(2 * np.pi * 900 * t) * 0.4
    # Add artificial stress patterns
    for i in range(0, len(stressed_synthetic), 500):
        if i + 500 < len(stressed_synthetic):
            stressed_synthetic[i:i+500] *= np.random.uniform(0.7, 1.3)
    stressed_synthetic += np.random.normal(0, 0.08, len(t))
    
    # Save test files
    test_files = {}
    
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
        sf.write(f.name, normal_voice, sr)
        test_files['normal'] = f.name
    
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
        sf.write(f.name, stressed_voice, sr)
        test_files['stressed'] = f.name
    
    with tempfile.NamedTemporaryFile(suffix='_synthetic.wav', delete=False) as f:
        sf.write(f.name, synthetic_voice, sr)
        test_files['synthetic'] = f.name
    
    with tempfile.NamedTemporaryFile(suffix='_stressed_synthetic.wav', delete=False) as f:
        sf.write(f.name, stressed_synthetic, sr)
        test_files['stressed_synthetic'] = f.name
    
    return test_files

def test_audio_processing():
    """Test the enhanced audio processing"""
    
    print("🎤 VOXCRYPT Enhanced Audio Processing Test")
    print("=" * 50)
    
    # Initialize processor
    processor = AudioProcessor()
    
    # Create test files
    print("Creating test audio files...")
    test_files = create_test_audio_files()
    
    # Test each audio type
    test_cases = [
        ('normal', 'Normal Voice (Low Stress, Low Spoofing)'),
        ('stressed', 'Stressed Voice (High Stress, Low Spoofing)'),
        ('synthetic', 'Synthetic Voice (Low Stress, High Spoofing)'),
        ('stressed_synthetic', 'Stressed Synthetic Voice (High Stress, High Spoofing)')
    ]
    
    results = []
    
    for file_key, description in test_cases:
        print(f"\n📊 Testing: {description}")
        print("-" * 40)
        
        try:
            # Analyze audio
            result = processor.analyze_audio(test_files[file_key])
            
            stress_score = result.get('vocal_stress_score', 0.0)
            spoofing_score = result.get('voice_spoofing_score', 0.0)
            
            print(f"Vocal Stress Score: {stress_score:.3f}")
            print(f"Voice Spoofing Score: {spoofing_score:.3f}")
            
            # Interpret results
            stress_level = "Low" if stress_score < 0.3 else "Medium" if stress_score < 0.7 else "High"
            spoofing_level = "Low" if spoofing_score < 0.3 else "Medium" if spoofing_score < 0.7 else "High"
            
            print(f"Stress Level: {stress_level}")
            print(f"Spoofing Level: {spoofing_level}")
            
            results.append({
                'type': file_key,
                'description': description,
                'stress_score': stress_score,
                'spoofing_score': spoofing_score,
                'stress_level': stress_level,
                'spoofing_level': spoofing_level
            })
            
        except Exception as e:
            print(f"❌ Error analyzing {file_key}: {e}")
            results.append({
                'type': file_key,
                'description': description,
                'stress_score': 0.0,
                'spoofing_score': 0.0,
                'stress_level': 'Error',
                'spoofing_level': 'Error'
            })
    
    # Summary
    print("\n" + "=" * 50)
    print("📋 SUMMARY RESULTS")
    print("=" * 50)
    
    for result in results:
        print(f"\n{result['description']}:")
        print(f"  Stress: {result['stress_score']:.3f} ({result['stress_level']})")
        print(f"  Spoofing: {result['spoofing_score']:.3f} ({result['spoofing_level']})")
    
    # Cleanup
    print(f"\n🧹 Cleaning up test files...")
    for file_path in test_files.values():
        try:
            os.unlink(file_path)
        except:
            pass
    
    print("✅ Test completed!")

if __name__ == "__main__":
    test_audio_processing()
