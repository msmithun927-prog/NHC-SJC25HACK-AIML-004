"""
VOXCRYPT Test Script
Test the basic functionality of the VOXCRYPT system
"""

import sys
import os
sys.path.append('src')

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    
    try:
        from nlp_processor import NLPProcessor
        print("SUCCESS: NLP Processor imported successfully")
    except ImportError as e:
        print(f"ERROR: Failed to import NLP Processor: {e}")
        return False
    
    try:
        from audio_processor import AudioProcessor
        print("SUCCESS: Audio Processor imported successfully")
    except ImportError as e:
        print(f"ERROR: Failed to import Audio Processor: {e}")
        return False
    
    try:
        from vision_processor import VisionProcessor
        print("SUCCESS: Vision Processor imported successfully")
    except ImportError as e:
        print(f"ERROR: Failed to import Vision Processor: {e}")
        return False
    
    try:
        from main_app import VOXCRYPTSystem
        print("SUCCESS: Main App imported successfully")
    except ImportError as e:
        print(f"ERROR: Failed to import Main App: {e}")
        return False
    
    return True

def test_data_generation():
    """Test data generation"""
    print("\nTesting data generation...")
    
    try:
        from main_app import VOXCRYPTSystem
        system = VOXCRYPTSystem()
        
        # Generate small sample
        data = system.generate_training_data(10)
        
        if len(data) == 10:
            print("SUCCESS: Data generation successful")
            return True
        else:
            print(f"ERROR: Expected 10 samples, got {len(data)}")
            return False
            
    except Exception as e:
        print(f"ERROR: Data generation failed: {e}")
        return False

def test_model_training():
    """Test model training with small dataset"""
    print("\nTesting model training...")
    
    try:
        from main_app import VOXCRYPTSystem
        system = VOXCRYPTSystem()
        
        # Generate small training set
        data = system.generate_training_data(100)
        
        # Train models
        results = system.train_all_models(data)
        
        if 'nlp' in results and 'audio' in results and 'vision' in results:
            print("SUCCESS: Model training successful")
            print(f"   NLP Accuracy: {results['nlp']['accuracy']:.3f}")
            print(f"   Audio Accuracy: {results['audio']['accuracy']:.3f}")
            print(f"   Vision Accuracy: {results['vision']['accuracy']:.3f}")
            return True
        else:
            print("ERROR: Model training failed - missing results")
            return False
            
    except Exception as e:
        print(f"ERROR: Model training failed: {e}")
        return False

def test_prediction():
    """Test prediction functionality"""
    print("\nTesting prediction...")
    
    try:
        from main_app import VOXCRYPTSystem
        system = VOXCRYPTSystem()
        
        # Generate and train with small dataset
        data = system.generate_training_data(50)
        system.train_all_models(data)
        
        # Test prediction
        result = system.analyze_transaction(
            text_data="URGENT: Your account has been suspended. Click here to verify immediately.",
            metadata={'transaction_id': 'TEST_001'}
        )
        
        if 'final_decision' in result and 'confidence' in result:
            print("SUCCESS: Prediction successful")
            print(f"   Decision: {result['final_decision']}")
            print(f"   Confidence: {result['confidence']:.3f}")
            return True
        else:
            print("ERROR: Prediction failed - missing results")
            return False
            
    except Exception as e:
        print(f"ERROR: Prediction failed: {e}")
        return False

def test_data_file():
    """Test that sample data file exists"""
    print("\nTesting data file...")
    
    if os.path.exists('data/master_log.csv'):
        print("SUCCESS: Sample data file exists")
        return True
    else:
        print("ERROR: Sample data file not found")
        return False

def main():
    print("VOXCRYPT - System Test Suite")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_data_file,
        test_data_generation,
        test_model_training,
        test_prediction
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print(f"\nTest Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("SUCCESS: All tests passed! VOXCRYPT is ready to use.")
        print("\nNext steps:")
        print("1. Run 'python start.py --setup' for full setup")
        print("2. Run 'python start.py --server' to start the API")
        print("3. Visit http://localhost:5000 for the web interface")
    else:
        print("WARNING: Some tests failed. Please check the errors above.")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
