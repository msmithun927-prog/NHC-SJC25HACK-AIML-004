"""
Core App Logic for VOXCRYPT - Multimodal Banking Fraud Detection
Handles fraud probability calculation and risk assessment
"""

import hashlib
import random
from datetime import datetime
from typing import Dict, List, Tuple

class AppLogic:
    def __init__(self):
        """Initialize app logic for fraud detection"""
        self.fraud_thresholds = {
            'low': 0.3,
            'medium': 0.6,
            'high': 0.8
        }
        
        self.risk_weights = {
            'text_risk': 0.4,
            'voice_spoofing': 0.3,
            'deepfake_score': 0.2,
            'vocal_stress': 0.05,
            'forgery_indicator': 0.05
        }
    
    def calculate_fraud_probability(self, text_risk: Dict, audio_scores: Dict, image_scores: Dict) -> Dict:
        """
        Calculate the final fraud probability based on multimodal analysis
        """
        # Extract individual risk scores
        keyword_score = text_risk.get('risk_score', 0.0)
        voice_spoofing_score = audio_scores.get('voice_spoofing_score', 0.0)
        deepfake_score = image_scores.get('deepfake_score', 0.0)
        vocal_stress_score = audio_scores.get('vocal_stress_score', 0.0)
        forgery_indicator = image_scores.get('forgery_indicator', 0.0)
        
        # Normalize scores to 0-1 range
        keyword_score = min(keyword_score / 5.0, 1.0)  # Normalize keyword score
        
        # Calculate weighted fraud probability
        weighted_sum = (
            keyword_score * self.risk_weights['text_risk'] +
            voice_spoofing_score * self.risk_weights['voice_spoofing'] +
            deepfake_score * self.risk_weights['deepfake_score'] +
            vocal_stress_score * self.risk_weights['vocal_stress'] +
            forgery_indicator * self.risk_weights['forgery_indicator']
        )
        
        # Apply additional risk factors
        additional_risk = self._calculate_additional_risk_factors(text_risk, audio_scores, image_scores)
        weighted_sum += additional_risk
        
        # Cap the final probability at 1.0
        final_probability = min(1.0, weighted_sum)
        
        # Determine risk level
        risk_level = self._determine_risk_level(final_probability)
        
        # Determine fraud type
        fraud_type = self._determine_fraud_type(keyword_score, voice_spoofing_score, deepfake_score)
        
        # Calculate confidence score
        confidence = self._calculate_confidence(text_risk, audio_scores, image_scores)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(final_probability, fraud_type, text_risk, audio_scores, image_scores)
        
        # Generate blockchain hash for audit trail
        blockchain_hash = self._generate_blockchain_hash(text_risk, audio_scores, image_scores, final_probability)
        
        # Generate analysis ID
        analysis_id = self._generate_analysis_id()
        
        # Risk factors breakdown
        risk_factors_breakdown = {
            'keyword_risk': keyword_score,
            'voice_spoofing_risk': voice_spoofing_score,
            'deepfake_risk': deepfake_score,
            'vocal_stress_risk': vocal_stress_score,
            'forgery_risk': forgery_indicator,
            'additional_risk': additional_risk
        }
        
        return {
            'fraud_probability': final_probability,
            'risk_level': risk_level,
            'fraud_type': fraud_type,
            'confidence': confidence,
            'recommendations': recommendations,
            'blockchain_hash': blockchain_hash,
            'analysis_id': analysis_id,
            'timestamp': datetime.now().isoformat(),
            'risk_factors': risk_factors_breakdown
        }
    
    def _calculate_additional_risk_factors(self, text_risk: Dict, audio_scores: Dict, image_scores: Dict) -> float:
        """Calculate additional risk factors based on combined analysis"""
        additional_risk = 0.0
        
        # Check for consistency across modalities
        text_risk_score = text_risk.get('risk_score', 0.0)
        voice_risk = audio_scores.get('voice_spoofing_score', 0.0) + audio_scores.get('vocal_stress_score', 0.0)
        image_risk = image_scores.get('deepfake_score', 0.0) + image_scores.get('forgery_indicator', 0.0)
        
        # If multiple modalities show high risk, increase probability
        high_risk_count = sum([
            text_risk_score > 2.0,
            voice_risk > 0.6,
            image_risk > 0.6
        ])
        
        if high_risk_count >= 2:
            additional_risk += 0.2
        elif high_risk_count == 1:
            additional_risk += 0.1
        
        # Check for urgency indicators in text
        found_keywords = text_risk.get('found_keywords', {})
        urgency_keywords = ['urgent', 'immediately', 'asap', 'emergency', 'act now']
        urgency_count = sum(1 for keyword in urgency_keywords if keyword in found_keywords)
        additional_risk += urgency_count * 0.05
        
        # Check for financial pressure indicators
        pressure_keywords = ['suspended', 'blocked', 'expire', 'deadline', 'owe']
        pressure_count = sum(1 for keyword in pressure_keywords if keyword in found_keywords)
        additional_risk += pressure_count * 0.03
        
        return min(additional_risk, 0.3)  # Cap additional risk at 0.3
    
    def _determine_risk_level(self, probability: float) -> str:
        """Determine risk level based on fraud probability"""
        if probability >= self.fraud_thresholds['high']:
            return "HIGH"
        elif probability >= self.fraud_thresholds['medium']:
            return "MEDIUM"
        elif probability >= self.fraud_thresholds['low']:
            return "LOW"
        else:
            return "MINIMAL"
    
    def _determine_fraud_type(self, keyword_score: float, voice_spoofing: float, deepfake_score: float) -> str:
        """Determine the most likely type of fraud based on scores"""
        fraud_types = []
        
        if keyword_score > 0.6:
            fraud_types.append("Phishing/Social Engineering")
        
        if voice_spoofing > 0.6:
            fraud_types.append("Voice Spoofing")
        
        if deepfake_score > 0.6:
            fraud_types.append("Deepfake/Image Manipulation")
        
        if not fraud_types:
            return "No specific fraud type detected"
        
        # Return the most prominent fraud type
        if len(fraud_types) == 1:
            return fraud_types[0]
        else:
            return f"Multiple: {', '.join(fraud_types)}"
    
    def _calculate_confidence(self, text_risk: Dict, audio_scores: Dict, image_scores: Dict) -> float:
        """Calculate confidence score for the analysis"""
        confidence_factors = []
        
        # Text analysis confidence
        text_confidence = min(len(text_risk.get('found_keywords', {})) / 10.0, 1.0)
        confidence_factors.append(text_confidence)
        
        # Audio analysis confidence
        audio_status = audio_scores.get('analysis_status', 'no_file')
        if audio_status == 'success':
            confidence_factors.append(0.9)
        elif audio_status == 'simulated':
            confidence_factors.append(0.6)
        else:
            confidence_factors.append(0.3)
        
        # Image analysis confidence
        image_status = image_scores.get('analysis_status', 'no_file')
        if image_status == 'success':
            confidence_factors.append(0.9)
        elif image_status == 'simulated':
            confidence_factors.append(0.6)
        else:
            confidence_factors.append(0.3)
        
        # Calculate average confidence
        avg_confidence = sum(confidence_factors) / len(confidence_factors)
        return min(avg_confidence, 1.0)
    
    def _generate_recommendations(self, probability: float, fraud_type: str, text_risk: Dict, audio_scores: Dict, image_scores: Dict) -> List[str]:
        """Generate recommendations based on analysis results"""
        recommendations = []
        
        if probability >= 0.8:
            recommendations.append("IMMEDIATE ACTION REQUIRED: Block transaction and contact security team")
            recommendations.append("Request additional authentication from customer")
            recommendations.append("Document all evidence for investigation")
        elif probability >= 0.6:
            recommendations.append("HIGH RISK: Request additional verification")
            recommendations.append("Consider manual review by fraud analyst")
            recommendations.append("Monitor account for suspicious activity")
        elif probability >= 0.3:
            recommendations.append("MEDIUM RISK: Enhanced monitoring recommended")
            recommendations.append("Consider additional verification steps")
        else:
            recommendations.append("LOW RISK: Standard processing may proceed")
        
        # Specific recommendations based on fraud type
        if "Phishing" in fraud_type or "Social Engineering" in fraud_type:
            recommendations.append("Educate customer about phishing scams")
            recommendations.append("Verify customer identity through secure channel")
        
        if "Voice Spoofing" in fraud_type:
            recommendations.append("Request voice verification through different method")
            recommendations.append("Use biometric authentication if available")
        
        if "Deepfake" in fraud_type or "Image Manipulation" in fraud_type:
            recommendations.append("Request original physical documents")
            recommendations.append("Use document verification service")
        
        # Audio-specific recommendations
        if audio_scores.get('vocal_stress_score', 0) > 0.7:
            recommendations.append("Customer appears stressed - offer support")
        
        if audio_scores.get('voice_spoofing_score', 0) > 0.6:
            recommendations.append("Voice analysis suggests potential spoofing")
        
        # Image-specific recommendations
        if image_scores.get('forgery_indicator', 0) > 0.6:
            recommendations.append("Image shows signs of editing - request original")
        
        if image_scores.get('deepfake_score', 0) > 0.6:
            recommendations.append("Image may be AI-generated - verify authenticity")
        
        return recommendations
    
    def _generate_blockchain_hash(self, text_risk: Dict, audio_scores: Dict, image_scores: Dict, probability: float) -> str:
        """Generate blockchain hash for audit trail"""
        # Create a string representation of key analysis data
        analysis_data = f"{text_risk.get('risk_score', 0):.3f}_{audio_scores.get('voice_spoofing_score', 0):.3f}_{image_scores.get('deepfake_score', 0):.3f}_{probability:.3f}_{datetime.now().isoformat()}"
        
        # Generate SHA-256 hash
        hash_object = hashlib.sha256(analysis_data.encode())
        return hash_object.hexdigest()[:16]  # Return first 16 characters
    
    def _generate_analysis_id(self) -> str:
        """Generate unique analysis ID"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        random_suffix = random.randint(1000, 9999)
        return f"VOX_{timestamp}_{random_suffix}"
    
    def get_risk_explanation(self, probability: float, risk_factors: Dict) -> str:
        """Generate human-readable explanation of risk assessment"""
        if probability >= 0.8:
            return f"HIGH RISK: Multiple indicators suggest fraudulent activity. Primary concerns: {self._get_primary_concerns(risk_factors)}"
        elif probability >= 0.6:
            return f"MEDIUM-HIGH RISK: Several suspicious indicators detected. Key factors: {self._get_primary_concerns(risk_factors)}"
        elif probability >= 0.3:
            return f"MEDIUM RISK: Some concerning patterns identified. Factors: {self._get_primary_concerns(risk_factors)}"
        else:
            return f"LOW RISK: Analysis shows normal patterns with minimal fraud indicators."
    
    def _get_primary_concerns(self, risk_factors: Dict) -> str:
        """Get primary concerns from risk factors"""
        concerns = []
        
        if risk_factors.get('keyword_risk', 0) > 0.5:
            concerns.append("suspicious text patterns")
        
        if risk_factors.get('voice_spoofing_risk', 0) > 0.5:
            concerns.append("potential voice spoofing")
        
        if risk_factors.get('deepfake_risk', 0) > 0.5:
            concerns.append("possible image manipulation")
        
        if risk_factors.get('vocal_stress_risk', 0) > 0.5:
            concerns.append("elevated vocal stress")
        
        if risk_factors.get('forgery_risk', 0) > 0.5:
            concerns.append("document forgery indicators")
        
        if not concerns:
            concerns.append("no major concerns")
        
        return ", ".join(concerns)
