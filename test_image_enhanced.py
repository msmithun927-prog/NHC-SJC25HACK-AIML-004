#!/usr/bin/env python3
"""
VOXCRYPT Enhanced Image Processing Test
Test the advanced deepfake and forgery detection algorithms
"""

import numpy as np
import cv2
from PIL import Image
import tempfile
import os
import sys

# Add src to path
sys.path.append('src')

from vision_processor import VisionProcessor

def create_test_images():
    """Create test images with different characteristics"""
    
    # Test 1: Normal image (low deepfake, low forgery)
    normal_img = np.random.randint(0, 255, (200, 200, 3), dtype=np.uint8)
    # Add some natural variation
    for i in range(0, 200, 20):
        for j in range(0, 200, 20):
            normal_img[i:i+10, j:j+10] = np.random.randint(0, 255, (10, 10, 3))
    
    # Test 2: Synthetic image (high deepfake, low forgery)
    synthetic_img = np.zeros((200, 200, 3), dtype=np.uint8)
    # Create very regular patterns (typical of synthetic images)
    for i in range(0, 200, 10):
        for j in range(0, 200, 10):
            color = (i + j) % 255
            synthetic_img[i:i+10, j:j+10] = [color, color//2, color//3]
    
    # Test 3: Forged image (low deepfake, high forgery)
    forged_img = np.random.randint(0, 255, (200, 200, 3), dtype=np.uint8)
    # Add obvious copy-paste regions
    forged_img[50:100, 50:100] = forged_img[150:200, 150:200]  # Copy-paste
    
    # Test 4: Deepfake + Forged image (high deepfake, high forgery)
    deepfake_forged = np.zeros((200, 200, 3), dtype=np.uint8)
    # Create regular patterns with copy-paste
    for i in range(0, 200, 15):
        for j in range(0, 200, 15):
            color = (i * j) % 255
            deepfake_forged[i:i+15, j:j+15] = [color, color, color]
    # Add copy-paste
    deepfake_forged[30:80, 30:80] = deepfake_forged[120:170, 120:170]
    
    # Save test images
    test_files = {}
    
    with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as f:
        img = Image.fromarray(normal_img)
        img.save(f.name)
        test_files['normal'] = f.name
    
    with tempfile.NamedTemporaryFile(suffix='_synthetic.jpg', delete=False) as f:
        img = Image.fromarray(synthetic_img)
        img.save(f.name)
        test_files['synthetic'] = f.name
    
    with tempfile.NamedTemporaryFile(suffix='_forged.jpg', delete=False) as f:
        img = Image.fromarray(forged_img)
        img.save(f.name)
        test_files['forged'] = f.name
    
    with tempfile.NamedTemporaryFile(suffix='_deepfake_forged.jpg', delete=False) as f:
        img = Image.fromarray(deepfake_forged)
        img.save(f.name)
        test_files['deepfake_forged'] = f.name
    
    return test_files

def test_image_processing():
    """Test the enhanced image processing"""
    
    print("VOXCRYPT Enhanced Image Processing Test")
    print("=" * 50)
    
    # Initialize processor
    processor = VisionProcessor()
    
    # Create test images
    print("Creating test images...")
    test_files = create_test_images()
    
    # Test each image type
    test_cases = [
        ('normal', 'Normal Image (Low Deepfake, Low Forgery)'),
        ('synthetic', 'Synthetic Image (High Deepfake, Low Forgery)'),
        ('forged', 'Forged Image (Low Deepfake, High Forgery)'),
        ('deepfake_forged', 'Deepfake + Forged Image (High Deepfake, High Forgery)')
    ]
    
    results = []
    
    for file_key, description in test_cases:
        print(f"\nTesting: {description}")
        print("-" * 40)
        
        try:
            # Analyze image
            result = processor.analyze_image(test_files[file_key])
            
            deepfake_score = result.get('deepfake_score', 0.0)
            forgery_score = result.get('forgery_indicator', 0.0)
            
            print(f"Deepfake Score: {deepfake_score:.3f}")
            print(f"Forgery Indicator: {forgery_score:.3f}")
            
            # Interpret results
            deepfake_level = "Low" if deepfake_score < 0.3 else "Medium" if deepfake_score < 0.7 else "High"
            forgery_level = "Low" if forgery_score < 0.3 else "Medium" if forgery_score < 0.7 else "High"
            
            print(f"Deepfake Level: {deepfake_level}")
            print(f"Forgery Level: {forgery_level}")
            
            results.append({
                'type': file_key,
                'description': description,
                'deepfake_score': deepfake_score,
                'forgery_score': forgery_score,
                'deepfake_level': deepfake_level,
                'forgery_level': forgery_level
            })
            
        except Exception as e:
            print(f"ERROR analyzing {file_key}: {e}")
            results.append({
                'type': file_key,
                'description': description,
                'deepfake_score': 0.0,
                'forgery_score': 0.0,
                'deepfake_level': 'Error',
                'forgery_level': 'Error'
            })
    
    # Summary
    print("\n" + "=" * 50)
    print("SUMMARY RESULTS")
    print("=" * 50)
    
    for result in results:
        print(f"\n{result['description']}:")
        print(f"  Deepfake: {result['deepfake_score']:.3f} ({result['deepfake_level']})")
        print(f"  Forgery: {result['forgery_score']:.3f} ({result['forgery_level']})")
    
    # Cleanup
    print(f"\nCleaning up test files...")
    for file_path in test_files.values():
        try:
            os.unlink(file_path)
        except:
            pass
    
    print("Test completed!")

if __name__ == "__main__":
    test_image_processing()

