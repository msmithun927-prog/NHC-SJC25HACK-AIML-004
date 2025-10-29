"""
VOXCRYPT App Logic - Core Prediction System
Central logic for calculating fraud probability and risk assessment
"""

import numpy as np
from typing import Dict, List, Tuple, Optional
import json
import hashlib
from datetime import datetime
from data_manager import VOXCRYPTDataManager

class VOXCRYPTAppLogic:
    """
    Core application logic for VOXCRYPT fraud detection system
    """
    
    def __init__(self):
        # Initialize data manager for real-time analytics
        self.data_manager = VOXCRYPTDataManager()
        
        # Define weights for different risk factors (Enhanced for better fraud detection)
        self.weights = {
            'keyword_weight': 0.7,      # Text keyword analysis weight (INCREASED)
            'spoofing_weight': 0.2,     # Voice spoofing weight
            'deepfake_weight': 0.2,     # Image deepfake weight
            'stress_weight': 0.1,       # Voice stress weight
            'forgery_weight': 0.1       # Image forgery weight
        }
        
        # Risk thresholds (More sensitive)
        self.thresholds = {
            'low_risk': 0.2,      # Lowered from 0.3
            'medium_risk': 0.5,   # Lowered from 0.7
            'high_risk': 0.8      # Lowered from 0.9
        }
        
        # Fraud type classifications
        self.fraud_types = {
            'phishing': ['urgent', 'click', 'verify', 'suspended'],
            'voice_spoofing': ['voice', 'call', 'phone'],
            'identity_theft': ['ssn', 'personal', 'identity'],
            'deepfake': ['image', 'photo', 'id'],
            'social_engineering': ['congratulations', 'winner', 'prize']
        }
    
    def calculate_fraud_probability(self, 
                                  text_risk: Dict[str, float], 
                                  audio_scores: Dict[str, float], 
                                  image_scores: Dict[str, float]) -> Dict[str, any]:
        """
        Calculate final fraud probability using weighted scoring system
        
        Args:
            text_risk (Dict[str, float]): Text analysis results
            audio_scores (Dict[str, float]): Audio analysis results
            image_scores (Dict[str, float]): Image analysis results
            
        Returns:
            Dict[str, any]: Complete fraud analysis results
        """
        try:
            # Extract key scores
            keyword_score = text_risk.get('risk_score', 0.0)
            spoofing_score = audio_scores.get('voice_spoofing_score', 0.0)
            deepfake_score = image_scores.get('deepfake_score', 0.0)
            stress_score = audio_scores.get('vocal_stress_score', 0.0)
            forgery_score = image_scores.get('forgery_indicator', 0.0)
            
            # Calculate weighted fraud probability
            fraud_probability = (
                keyword_score * self.weights['keyword_weight'] +
                spoofing_score * self.weights['spoofing_weight'] +
                deepfake_score * self.weights['deepfake_weight'] +
                stress_score * self.weights['stress_weight'] +
                forgery_score * self.weights['forgery_weight']
            )
            
            # Ensure probability is capped at 1.0
            fraud_probability = min(fraud_probability, 1.0)
            
            # Determine risk level
            risk_level = self._determine_risk_level(fraud_probability)
            
            # Determine fraud type
            fraud_type = self._determine_fraud_type(text_risk, audio_scores, image_scores)
            
            # Calculate confidence score
            confidence = self._calculate_confidence(text_risk, audio_scores, image_scores)
            
            # Generate risk factors breakdown
            risk_factors = self._generate_risk_factors_breakdown(
                keyword_score, spoofing_score, deepfake_score, stress_score, forgery_score
            )
            
            # Generate recommendations
            recommendations = self._generate_recommendations(risk_level, fraud_type, risk_factors)
            
            # Generate blockchain hash for audit trail
            blockchain_hash = self._generate_blockchain_hash(
                text_risk, audio_scores, image_scores, fraud_probability
            )
            
            # Create analysis result
            analysis_result = {
                'fraud_probability': fraud_probability,
                'risk_level': risk_level,
                'fraud_type': fraud_type,
                'confidence': confidence,
                'risk_factors': risk_factors,
                'recommendations': recommendations,
                'blockchain_hash': blockchain_hash,
                'timestamp': datetime.now().isoformat(),
                'analysis_id': self._generate_analysis_id()
            }
            
            # Store analysis result for real-time analytics
            self._store_analysis_for_analytics(analysis_result, text_risk, audio_scores, image_scores)
            
            return analysis_result
            
        except Exception as e:
            print(f"Error calculating fraud probability: {e}")
            return {
                'fraud_probability': 0.0,
                'risk_level': 'UNKNOWN',
                'fraud_type': 'UNKNOWN',
                'confidence': 0.0,
                'risk_factors': {},
                'recommendations': ['Error in analysis'],
                'blockchain_hash': '',
                'timestamp': datetime.now().isoformat(),
                'analysis_id': self._generate_analysis_id(),
                'error': str(e)
            }
    
    def _determine_risk_level(self, fraud_probability: float) -> str:
        """
        Determine risk level based on fraud probability
        
        Args:
            fraud_probability (float): Calculated fraud probability
            
        Returns:
            str: Risk level (LOW, MEDIUM, HIGH, CRITICAL)
        """
        if fraud_probability < self.thresholds['low_risk']:
            return 'LOW'
        elif fraud_probability < self.thresholds['medium_risk']:
            return 'MEDIUM'
        elif fraud_probability < self.thresholds['high_risk']:
            return 'HIGH'
        else:
            return 'CRITICAL'
    
    def _determine_fraud_type(self, text_risk: Dict, audio_scores: Dict, image_scores: Dict) -> str:
        """
        Determine the most likely fraud type based on analysis results
        
        Args:
            text_risk (Dict): Text analysis results
            audio_scores (Dict): Audio analysis results
            image_scores (Dict): Image analysis results
            
        Returns:
            str: Predicted fraud type
        """
        fraud_scores = {}
        
        # Analyze text for fraud type indicators
        found_keywords = text_risk.get('found_keywords', {})
        for fraud_type, keywords in self.fraud_types.items():
            score = 0.0
            for keyword in keywords:
                if keyword in found_keywords:
                    score += found_keywords[keyword]
            fraud_scores[fraud_type] = score
        
        # Add audio-based fraud type indicators
        if audio_scores.get('voice_spoofing_score', 0) > 0.7:
            fraud_scores['voice_spoofing'] = fraud_scores.get('voice_spoofing', 0) + 0.5
        
        # Add image-based fraud type indicators
        if image_scores.get('deepfake_score', 0) > 0.7:
            fraud_scores['deepfake'] = fraud_scores.get('deepfake', 0) + 0.5
        
        if image_scores.get('forgery_indicator', 0) > 0.7:
            fraud_scores['identity_theft'] = fraud_scores.get('identity_theft', 0) + 0.3
        
        # Return the fraud type with highest score
        if fraud_scores:
            return max(fraud_scores, key=fraud_scores.get)
        else:
            return 'UNKNOWN'
    
    def _calculate_confidence(self, text_risk: Dict, audio_scores: Dict, image_scores: Dict) -> float:
        """
        Calculate confidence score for the analysis
        
        Args:
            text_risk (Dict): Text analysis results
            audio_scores (Dict): Audio analysis results
            image_scores (Dict): Image analysis results
            
        Returns:
            float: Confidence score between 0 and 1
        """
        try:
            # Base confidence on data availability and quality
            confidence_factors = []
            
            # Text analysis confidence
            if text_risk.get('found_keywords'):
                confidence_factors.append(0.8)
            else:
                confidence_factors.append(0.3)
            
            # Audio analysis confidence
            if audio_scores.get('vocal_stress_score', 0) > 0 or audio_scores.get('voice_spoofing_score', 0) > 0:
                confidence_factors.append(0.7)
            else:
                confidence_factors.append(0.2)
            
            # Image analysis confidence
            if image_scores.get('forgery_indicator', 0) > 0 or image_scores.get('deepfake_score', 0) > 0:
                confidence_factors.append(0.7)
            else:
                confidence_factors.append(0.2)
            
            # Calculate average confidence
            confidence = np.mean(confidence_factors) if confidence_factors else 0.5
            
            return min(max(confidence, 0.0), 1.0)
            
        except Exception as e:
            print(f"Error calculating confidence: {e}")
            return 0.5
    
    def _generate_risk_factors_breakdown(self, keyword_score: float, spoofing_score: float, 
                                       deepfake_score: float, stress_score: float, forgery_score: float) -> Dict[str, any]:
        """
        Generate detailed risk factors breakdown
        
        Args:
            keyword_score (float): Keyword risk score
            spoofing_score (float): Voice spoofing score
            deepfake_score (float): Deepfake score
            stress_score (float): Voice stress score
            forgery_score (float): Forgery indicator score
            
        Returns:
            Dict[str, any]: Risk factors breakdown
        """
        return {
            'text_analysis': {
                'keyword_risk': keyword_score,
                'weight': self.weights['keyword_weight'],
                'contribution': keyword_score * self.weights['keyword_weight'],
                'level': self._get_score_level(keyword_score)
            },
            'audio_analysis': {
                'voice_spoofing': spoofing_score,
                'vocal_stress': stress_score,
                'spoofing_weight': self.weights['spoofing_weight'],
                'stress_weight': self.weights['stress_weight'],
                'spoofing_contribution': spoofing_score * self.weights['spoofing_weight'],
                'stress_contribution': stress_score * self.weights['stress_weight'],
                'spoofing_level': self._get_score_level(spoofing_score),
                'stress_level': self._get_score_level(stress_score)
            },
            'image_analysis': {
                'deepfake_score': deepfake_score,
                'forgery_indicator': forgery_score,
                'deepfake_weight': self.weights['deepfake_weight'],
                'forgery_weight': self.weights['forgery_weight'],
                'deepfake_contribution': deepfake_score * self.weights['deepfake_weight'],
                'forgery_contribution': forgery_score * self.weights['forgery_weight'],
                'deepfake_level': self._get_score_level(deepfake_score),
                'forgery_level': self._get_score_level(forgery_score)
            }
        }
    
    def _get_score_level(self, score: float) -> str:
        """Convert score to level"""
        if score < 0.3:
            return 'LOW'
        elif score < 0.7:
            return 'MEDIUM'
        else:
            return 'HIGH'
    
    def _generate_recommendations(self, risk_level: str, fraud_type: str, risk_factors: Dict) -> List[str]:
        """
        Generate recommendations based on analysis results
        
        Args:
            risk_level (str): Risk level
            fraud_type (str): Fraud type
            risk_factors (Dict): Risk factors breakdown
            
        Returns:
            List[str]: List of recommendations
        """
        recommendations = []
        
        # General recommendations based on risk level
        if risk_level == 'CRITICAL':
            recommendations.extend([
                "IMMEDIATE ACTION REQUIRED: Block transaction and contact security team",
                "Verify customer identity through multiple channels",
                "Flag account for enhanced monitoring"
            ])
        elif risk_level == 'HIGH':
            recommendations.extend([
                "Additional verification required before processing",
                "Contact customer for identity confirmation",
                "Review transaction history for patterns"
            ])
        elif risk_level == 'MEDIUM':
            recommendations.extend([
                "Enhanced monitoring recommended",
                "Verify transaction details with customer",
                "Consider additional security questions"
            ])
        else:
            recommendations.extend([
                "Transaction appears legitimate",
                "Continue with standard processing",
                "Monitor for any unusual patterns"
            ])
        
        # Specific recommendations based on fraud type
        if fraud_type == 'phishing':
            recommendations.append("Educate customer about phishing attempts")
        elif fraud_type == 'voice_spoofing':
            recommendations.append("Verify caller through alternative communication channel")
        elif fraud_type == 'deepfake':
            recommendations.append("Request additional identity verification documents")
        elif fraud_type == 'identity_theft':
            recommendations.append("Freeze account and contact law enforcement")
        
        # Specific recommendations based on risk factors
        if risk_factors['text_analysis']['keyword_risk'] > 0.7:
            recommendations.append("High-risk keywords detected in communication")
        
        if risk_factors['audio_analysis']['voice_spoofing'] > 0.7:
            recommendations.append("Potential voice spoofing detected")
        
        if risk_factors['image_analysis']['deepfake_score'] > 0.7:
            recommendations.append("Potential deepfake image detected")
        
        return recommendations
    
    def _generate_blockchain_hash(self, text_risk: Dict, audio_scores: Dict, 
                                image_scores: Dict, fraud_probability: float) -> str:
        """
        Generate blockchain hash for audit trail
        
        Args:
            text_risk (Dict): Text analysis results
            audio_scores (Dict): Audio analysis results
            image_scores (Dict): Image analysis results
            fraud_probability (float): Final fraud probability
            
        Returns:
            str: Blockchain hash
        """
        try:
            # Convert numpy types to Python types for JSON serialization
            def convert_numpy_types(obj):
                if isinstance(obj, np.integer):
                    return int(obj)
                elif isinstance(obj, np.floating):
                    return float(obj)
                elif isinstance(obj, np.ndarray):
                    return obj.tolist()
                elif isinstance(obj, dict):
                    return {key: convert_numpy_types(value) for key, value in obj.items()}
                elif isinstance(obj, list):
                    return [convert_numpy_types(item) for item in obj]
                else:
                    return obj
            
            # Create data string for hashing
            data_string = json.dumps({
                'text_risk': convert_numpy_types(text_risk),
                'audio_scores': convert_numpy_types(audio_scores),
                'image_scores': convert_numpy_types(image_scores),
                'fraud_probability': float(fraud_probability),
                'timestamp': datetime.now().isoformat()
            }, sort_keys=True)
            
            # Generate SHA-256 hash
            hash_object = hashlib.sha256(data_string.encode())
            return hash_object.hexdigest()
            
        except Exception as e:
            print(f"Error generating blockchain hash: {e}")
            return "ERROR_HASH"
    
    def _generate_analysis_id(self) -> str:
        """
        Generate unique analysis ID
        
        Returns:
            str: Unique analysis ID
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        random_suffix = np.random.randint(1000, 9999)
        return f"VOXCRYPT_{timestamp}_{random_suffix}"
    
    def _store_analysis_for_analytics(self, analysis_result: Dict, text_risk: Dict, audio_scores: Dict, image_scores: Dict):
        """
        Store analysis result for real-time analytics
        
        Args:
            analysis_result (Dict): Complete analysis result
            text_risk (Dict): Text analysis results
            audio_scores (Dict): Audio analysis results
            image_scores (Dict): Image analysis results
        """
        try:
            # Prepare data for storage
            analysis_data = {
                'analysis_type': 'multimodal',  # Default to multimodal
                'input_data': {
                    'text_analysis': text_risk,
                    'audio_analysis': audio_scores,
                    'image_analysis': image_scores
                },
                'results': {
                    'text_analysis': text_risk,
                    'audio_analysis': audio_scores,
                    'image_analysis': image_scores,
                    'final_analysis': analysis_result
                },
                'risk_score': analysis_result.get('fraud_probability', 0.0),
                'fraud_probability': analysis_result.get('fraud_probability', 0.0),
                'blockchain_hash': analysis_result.get('blockchain_hash', ''),
                'location': 'Unknown',  # Could be enhanced with IP geolocation
                'user_agent': 'VOXCRYPT_WebApp'
            }
            
            # Store in database
            session_id = self.data_manager.store_analysis_result(analysis_data)
            print(f"Analysis stored with session ID: {session_id}")
            
        except Exception as e:
            print(f"Error storing analysis for analytics: {e}")
    
    def get_risk_summary(self, analysis_results: Dict) -> Dict[str, any]:
        """
        Get comprehensive risk summary for display
        
        Args:
            analysis_results (Dict): Complete analysis results
            
        Returns:
            Dict[str, any]: Risk summary
        """
        return {
            'fraud_probability': analysis_results.get('fraud_probability', 0.0),
            'risk_level': analysis_results.get('risk_level', 'UNKNOWN'),
            'fraud_type': analysis_results.get('fraud_type', 'UNKNOWN'),
            'confidence': analysis_results.get('confidence', 0.0),
            'recommendations': analysis_results.get('recommendations', []),
            'blockchain_hash': analysis_results.get('blockchain_hash', ''),
            'analysis_id': analysis_results.get('analysis_id', ''),
            'timestamp': analysis_results.get('timestamp', ''),
            'risk_factors': analysis_results.get('risk_factors', {})
        }

# Example usage and testing
if __name__ == "__main__":
    # Initialize app logic
    app_logic = VOXCRYPTAppLogic()
    
    # Sample analysis results
    text_risk = {
        'risk_score': 0.8,
        'found_keywords': {'urgent': 0.25, 'suspended': 0.30, 'click': 0.20}
    }
    
    audio_scores = {
        'vocal_stress_score': 0.6,
        'voice_spoofing_score': 0.3
    }
    
    image_scores = {
        'forgery_indicator': 0.4,
        'deepfake_score': 0.2
    }
    
    print("VOXCRYPT App Logic - Core Prediction System")
    print("=" * 50)
    
    # Calculate fraud probability
    results = app_logic.calculate_fraud_probability(text_risk, audio_scores, image_scores)
    
    print(f"Fraud Probability: {results['fraud_probability']:.3f}")
    print(f"Risk Level: {results['risk_level']}")
    print(f"Fraud Type: {results['fraud_type']}")
    print(f"Confidence: {results['confidence']:.3f}")
    print(f"Analysis ID: {results['analysis_id']}")
    print(f"Blockchain Hash: {results['blockchain_hash'][:16]}...")
    
    print("\nRecommendations:")
    for i, rec in enumerate(results['recommendations'], 1):
        print(f"{i}. {rec}")
    
    print("\nRisk Factors Breakdown:")
    risk_factors = results['risk_factors']
    print(f"Text Analysis: {risk_factors['text_analysis']['level']} ({risk_factors['text_analysis']['keyword_risk']:.3f})")
    print(f"Voice Spoofing: {risk_factors['audio_analysis']['spoofing_level']} ({risk_factors['audio_analysis']['voice_spoofing']:.3f})")
    print(f"Deepfake Score: {risk_factors['image_analysis']['deepfake_level']} ({risk_factors['image_analysis']['deepfake_score']:.3f})")

