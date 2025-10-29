#!/usr/bin/env python3
"""
Test script to verify VOXCRYPT functions work
"""

import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from src.nlp_processor import NLPProcessor
    from src.audio_processor import AudioProcessor
    from src.vision_processor import VisionProcessor
    from src.app_logic import AppLogic
    
    print("SUCCESS: All imports successful")
    
    # Test processors
    nlp = NLPProcessor()
    audio = AudioProcessor()
    vision = VisionProcessor()
    app_logic = AppLogic()
    
    print("SUCCESS: All processors initialized")
    
    # Test perform_analysis function
    def perform_analysis(transaction_text, voice_file_path, image_file_path, processors):
        """Perform complete fraud analysis"""
        
        # Text analysis
        text_risk_score, found_keywords = processors['nlp'].analyze_text_risk(transaction_text)
        text_embedding = processors['nlp'].get_text_embedding(transaction_text)
        
        text_risk = {
            'risk_score': text_risk_score,
            'found_keywords': found_keywords,
            'sentiment_positive': text_embedding[0],
            'sentiment_negative': text_embedding[1], 
            'sentiment_neutral': text_embedding[2]
        }
        
        # Audio analysis
        if voice_file_path:
            audio_scores = processors['audio'].analyze_audio(voice_file_path)
        else:
            audio_scores = {
                'vocal_stress_score': 0.0,
                'voice_spoofing_score': 0.0,
                'audio_quality_score': 0.0,
                'analysis_status': 'no_file'
            }
        
        # Image analysis
        if image_file_path:
            image_scores = processors['vision'].analyze_image(image_file_path)
        else:
            image_scores = {
                'forgery_indicator': 0.0,
                'deepfake_score': 0.0,
                'image_quality_score': 0.0,
                'analysis_status': 'no_file'
            }
        
        # Calculate final fraud probability
        fraud_analysis = processors['app_logic'].calculate_fraud_probability(
            text_risk, audio_scores, image_scores
        )
        
        # Combine all results
        return {
            'text_analysis': text_risk,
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
            'timestamp': '2025-10-28T23:30:00',
            'risk_factors': fraud_analysis['risk_factors']
        }
    
    # Test the function
    processors = {
        'nlp': nlp,
        'audio': audio,
        'vision': vision,
        'app_logic': app_logic
    }
    
    result = perform_analysis("Test transaction", None, None, processors)
    print("SUCCESS: perform_analysis function works!")
    print(f"Fraud probability: {result['fraud_probability']:.2%}")
    print(f"Risk level: {result['risk_level']}")
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
