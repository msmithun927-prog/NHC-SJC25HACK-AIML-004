"""
Test script for FinBERT functionality in VOXCRYPT NLP Processor
"""

import sys
import os
sys.path.append('src')

def test_finbert_functionality():
    """Test the FinBERT text embedding functionality"""
    print("VOXCRYPT FinBERT Test")
    print("=" * 50)
    
    try:
        from nlp_processor import NLPProcessor
        
        # Initialize processor
        print("Initializing NLP Processor with FinBERT...")
        nlp_processor = NLPProcessor()
        
        # Test texts for financial sentiment analysis
        test_texts = [
            "Your account has been suspended. Click here to verify immediately.",
            "Thank you for your recent transaction. Your payment has been processed.",
            "Stock prices are rising significantly today.",
            "The market is experiencing a major downturn.",
            "Congratulations! You've won $1000. Click here to claim your prize.",
            "Your monthly statement is now available for review.",
            "URGENT: Your account will be closed unless you verify your identity now!",
            "Payment of $500.00 has been successfully processed.",
            "Free money offer! No cost to you. Wire transfer required immediately.",
            "Your balance inquiry shows $1,234.56 available funds."
        ]
        
        print("\nTesting FinBERT Text Embeddings:")
        print("-" * 50)
        
        for i, text in enumerate(test_texts, 1):
            print(f"\n{i}. Text: {text}")
            
            # Get FinBERT embedding
            embedding = nlp_processor.get_text_embedding(text)
            
            print(f"   FinBERT Embedding [Positive, Negative, Neutral]: {embedding}")
            
            # Determine sentiment
            if embedding[0] > 0.5:
                sentiment = "Positive"
            elif embedding[1] > 0.5:
                sentiment = "Negative"
            else:
                sentiment = "Neutral"
            
            print(f"   Predicted Sentiment: {sentiment}")
            print(f"   Confidence: {max(embedding):.3f}")
        
        print("\n" + "=" * 50)
        print("FinBERT test completed successfully!")
        
        return True
        
    except ImportError as e:
        print(f"Error importing NLPProcessor: {e}")
        print("Make sure you're in the VOXCRYPT directory and all dependencies are installed.")
        return False
    except Exception as e:
        print(f"Error during FinBERT test: {e}")
        return False

def test_fraud_detection():
    """Test fraud detection with FinBERT features"""
    print("\nTesting Fraud Detection with FinBERT Features:")
    print("-" * 50)
    
    try:
        from nlp_processor import NLPProcessor
        
        # Initialize processor
        nlp_processor = NLPProcessor()
        
        # Sample texts for fraud detection
        fraud_texts = [
            "URGENT: Your account has been suspended. Click here to verify immediately or it will be closed.",
            "Congratulations! You've won $10,000! Click this link to claim your prize now.",
            "Free money offer! No cost to you. Wire transfer required immediately."
        ]
        
        legitimate_texts = [
            "Thank you for your recent transaction. Your payment has been processed successfully.",
            "Your monthly statement is now available. Please review your account activity.",
            "Your balance inquiry shows $1,234.56 available funds."
        ]
        
        print("Fraud Detection Results:")
        print("-" * 30)
        
        for text in fraud_texts + legitimate_texts:
            # Extract features including FinBERT embeddings
            features = nlp_processor.extract_text_features(text)
            
            print(f"\nText: {text[:60]}...")
            print(f"FinBERT Positive: {features.get('finbert_positive', 0):.3f}")
            print(f"FinBERT Negative: {features.get('finbert_negative', 0):.3f}")
            print(f"FinBERT Neutral: {features.get('finbert_neutral', 0):.3f}")
            print(f"Fraud Pattern Score: {features.get('fraud_pattern_score', 0)}")
            print(f"Urgency Score: {features.get('urgency_score', 0)}")
        
        return True
        
    except Exception as e:
        print(f"Error during fraud detection test: {e}")
        return False

if __name__ == "__main__":
    print("Installing required dependencies...")
    os.system("pip install transformers torch")
    
    print("\nStarting FinBERT tests...")
    
    # Test FinBERT functionality
    finbert_success = test_finbert_functionality()
    
    # Test fraud detection
    fraud_success = test_fraud_detection()
    
    if finbert_success and fraud_success:
        print("\n🎉 All FinBERT tests passed successfully!")
        print("VOXCRYPT NLP Processor is ready with FinBERT integration.")
    else:
        print("\n❌ Some tests failed. Please check the errors above.")

