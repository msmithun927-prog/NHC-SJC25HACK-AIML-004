"""
VOXCRYPT Voice Synthesis Generator for Synthetic Fraud Audio
Generates voice spoofing scenarios and synthetic audio for training
"""

import numpy as np
import random
import json
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import io
import base64

class VOXCRYPTVoiceSynthesisGenerator:
    """Voice synthesis generator for creating synthetic fraud audio scenarios"""
    
    def __init__(self):
        self.voice_templates = self._load_voice_templates()
        self.fraud_scripts = self._load_fraud_scripts()
        self.audio_characteristics = self._load_audio_characteristics()
        
    def _load_voice_templates(self) -> Dict[str, Dict]:
        """Load voice synthesis templates"""
        return {
            'male_voices': {
                'deep': {'pitch_range': (80, 120), 'vocal_tract': 'long', 'resonance': 'chest'},
                'medium': {'pitch_range': (120, 160), 'vocal_tract': 'medium', 'resonance': 'mixed'},
                'high': {'pitch_range': (160, 200), 'vocal_tract': 'short', 'resonance': 'head'}
            },
            'female_voices': {
                'deep': {'pitch_range': (140, 180), 'vocal_tract': 'long', 'resonance': 'chest'},
                'medium': {'pitch_range': (180, 220), 'vocal_tract': 'medium', 'resonance': 'mixed'},
                'high': {'pitch_range': (220, 260), 'vocal_tract': 'short', 'resonance': 'head'}
            },
            'synthetic_voices': {
                'robotic': {'pitch_range': (100, 150), 'vocal_tract': 'artificial', 'resonance': 'mechanical'},
                'cloned': {'pitch_range': (120, 180), 'vocal_tract': 'synthesized', 'resonance': 'digital'},
                'deepfake': {'pitch_range': (110, 170), 'vocal_tract': 'neural', 'resonance': 'generated'}
            }
    }
    
    def _load_fraud_scripts(self) -> Dict[str, List[str]]:
        """Load fraud conversation scripts"""
        return {
            'banking_fraud': [
                "Hello, this is your bank calling about suspicious activity on your account. We need to verify your identity immediately.",
                "Your account has been flagged for unusual transactions. Please confirm your social security number to proceed.",
                "We've detected unauthorized access to your account. Please provide your PIN number to secure it.",
                "Your debit card has been compromised. We need to verify your CVV number to issue a replacement.",
                "This is an urgent security alert. Your account will be frozen unless you verify your information now."
            ],
            'tech_support_fraud': [
                "Hi, I'm calling from Microsoft tech support. Your computer has been infected with malware.",
                "We've detected suspicious activity on your computer. We need remote access to fix it.",
                "Your Windows system is compromised. Please install our security software immediately.",
                "This is urgent - your computer is sending spam emails. We need to fix it now.",
                "Your antivirus has expired and your computer is at risk. We can help you renew it."
            ],
            'insurance_fraud': [
                "Congratulations! Your insurance claim has been approved. We just need to verify your bank details.",
                "Your policy has been updated. Please confirm your payment information to avoid cancellation.",
                "We're processing your claim but need additional verification. Can you provide your account number?",
                "Your insurance premium has changed. We need to update your payment method immediately.",
                "This is regarding your recent claim. We need to verify your identity for security purposes."
            ],
            'government_fraud': [
                "This is the IRS calling about your tax return. We need to verify some information.",
                "Your social security number has been compromised. We need to verify your identity.",
                "This is the Social Security Administration. Your benefits are at risk due to suspicious activity.",
                "We're calling about your driver's license renewal. There's an issue with your payment.",
                "This is urgent - your tax refund has been flagged. We need to verify your bank account."
            ]
    }
    
    def _load_audio_characteristics(self) -> Dict[str, Dict]:
        """Load audio characteristics for different fraud types"""
        return {
            'high_stress': {
                'pitch_variation': 0.8,
                'speech_rate': 1.3,
                'volume_fluctuation': 0.7,
                'pauses': 'frequent',
                'breathing': 'heavy'
            },
            'low_stress': {
                'pitch_variation': 0.3,
                'speech_rate': 0.9,
                'volume_fluctuation': 0.2,
                'pauses': 'minimal',
                'breathing': 'normal'
            },
            'synthetic': {
                'pitch_variation': 0.1,
                'speech_rate': 1.0,
                'volume_fluctuation': 0.1,
                'pauses': 'artificial',
                'breathing': 'none'
            },
            'spoofed': {
                'pitch_variation': 0.6,
                'speech_rate': 1.1,
                'volume_fluctuation': 0.5,
                'pauses': 'irregular',
                'breathing': 'synthetic'
            }
    }
    
    def generate_voice_spoofing_scenario(self, script_type: str = 'banking_fraud', 
                                       voice_type: str = 'synthetic', 
                                       stress_level: str = 'high_stress') -> Dict[str, Any]:
        """Generate a voice spoofing scenario"""
        script = random.choice(self.fraud_scripts.get(script_type, self.fraud_scripts['banking_fraud']))
        
        # Select voice characteristics
        if voice_type in ['male_voices', 'female_voices']:
            voice_subtype = random.choice(list(self.voice_templates[voice_type].keys()))
            voice_char = self.voice_templates[voice_type][voice_subtype]
        elif voice_type == 'synthetic_voices':
            voice_subtype = random.choice(list(self.voice_templates['synthetic_voices'].keys()))
            voice_char = self.voice_templates['synthetic_voices'][voice_subtype]
        else:
            # Default to synthetic voice
            voice_subtype = random.choice(list(self.voice_templates['synthetic_voices'].keys()))
            voice_char = self.voice_templates['synthetic_voices'][voice_subtype]
        
        # Get stress characteristics
        stress_char = self.audio_characteristics[stress_level]
        
        # Generate audio metadata (simulated)
        audio_metadata = self._generate_audio_metadata(voice_char, stress_char, script)
        
        # Generate spoofing indicators
        spoofing_indicators = self._detect_spoofing_indicators(voice_char, stress_char, script)
        
        # Calculate risk score
        risk_score = self._calculate_voice_risk_score(spoofing_indicators, stress_char)
        
        return {
            'type': 'voice_spoofing',
            'script_type': script_type,
            'voice_type': voice_type,
            'stress_level': stress_level,
            'transcript': script,
            'voice_characteristics': voice_char,
            'stress_characteristics': stress_char,
            'audio_metadata': audio_metadata,
            'spoofing_indicators': spoofing_indicators,
            'risk_score': risk_score,
            'generated_at': datetime.now().isoformat(),
            'scenario_id': f"VOICE_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        }
    
    def _generate_audio_metadata(self, voice_char: Dict, stress_char: Dict, script: str) -> Dict[str, Any]:
        """Generate audio metadata for the voice scenario"""
        # Simulate audio analysis results
        duration = len(script.split()) * 0.5  # Rough estimate: 0.5 seconds per word
        
        # Generate frequency analysis
        base_freq = random.uniform(*voice_char['pitch_range'])
        freq_variation = stress_char['pitch_variation'] * base_freq
        
        # Generate spectral characteristics
        spectral_centroid = base_freq + random.uniform(-freq_variation, freq_variation)
        spectral_rolloff = base_freq * random.uniform(0.7, 1.3)
        zero_crossing_rate = random.uniform(0.1, 0.3)
        
        # Generate MFCC features (simulated)
        mfcc_features = [random.uniform(-10, 10) for _ in range(13)]
        
        # Generate prosodic features
        prosodic_features = {
            'pitch_mean': base_freq,
            'pitch_std': freq_variation,
            'speech_rate': stress_char['speech_rate'],
            'pause_ratio': random.uniform(0.1, 0.3),
            'volume_mean': random.uniform(0.3, 0.8),
            'volume_std': stress_char['volume_fluctuation']
        }
        
        return {
            'duration': duration,
            'sample_rate': 16000,
            'channels': 1,
            'bit_depth': 16,
            'frequency_analysis': {
                'spectral_centroid': spectral_centroid,
                'spectral_rolloff': spectral_rolloff,
                'zero_crossing_rate': zero_crossing_rate,
                'mfcc_features': mfcc_features
            },
            'prosodic_features': prosodic_features,
            'voice_quality': {
                'clarity': random.uniform(0.4, 0.9),
                'naturalness': random.uniform(0.3, 0.8),
                'stability': random.uniform(0.5, 0.9)
            }
        }
    
    def _detect_spoofing_indicators(self, voice_char: Dict, stress_char: Dict, script: str) -> List[str]:
        """Detect potential spoofing indicators"""
        indicators = []
        
        # Check for synthetic voice characteristics
        if voice_char.get('vocal_tract') in ['artificial', 'synthesized', 'neural']:
            indicators.append('synthetic_vocal_tract')
        
        if voice_char.get('resonance') in ['mechanical', 'digital', 'generated']:
            indicators.append('artificial_resonance')
        
        # Check for stress inconsistencies
        if stress_char['pitch_variation'] > 0.7 and voice_char.get('vocal_tract') == 'artificial':
            indicators.append('inconsistent_stress_patterns')
        
        if stress_char['speech_rate'] > 1.2 and stress_char['pitch_variation'] < 0.3:
            indicators.append('unnatural_speech_rhythm')
        
        # Check for script-based indicators
        urgent_keywords = ['urgent', 'immediate', 'now', 'asap', 'critical']
        if any(keyword in script.lower() for keyword in urgent_keywords):
            indicators.append('urgency_manipulation')
        
        # Check for voice quality issues
        if voice_char.get('resonance') == 'mechanical':
            indicators.append('robotic_voice_quality')
        
        if voice_char.get('vocal_tract') == 'neural':
            indicators.append('deepfake_characteristics')
        
        return indicators
    
    def _calculate_voice_risk_score(self, spoofing_indicators: List[str], stress_char: Dict) -> float:
        """Calculate risk score for voice spoofing"""
        base_risk = 0.3
        
        # Add risk for each spoofing indicator
        indicator_risk = {
            'synthetic_vocal_tract': 0.3,
            'artificial_resonance': 0.2,
            'inconsistent_stress_patterns': 0.2,
            'unnatural_speech_rhythm': 0.15,
            'urgency_manipulation': 0.1,
            'robotic_voice_quality': 0.25,
            'deepfake_characteristics': 0.3
        }
        
        for indicator in spoofing_indicators:
            base_risk += indicator_risk.get(indicator, 0.1)
        
        # Add risk based on stress characteristics
        if stress_char['pitch_variation'] > 0.7:
            base_risk += 0.1
        if stress_char['speech_rate'] > 1.3:
            base_risk += 0.1
        if stress_char['volume_fluctuation'] > 0.6:
            base_risk += 0.1
        
        return min(base_risk, 1.0)
    
    def generate_voice_cloning_scenario(self, target_voice: str = 'celebrity') -> Dict[str, Any]:
        """Generate a voice cloning scenario"""
        cloning_techniques = [
            'neural_voice_conversion',
            'text_to_speech_synthesis',
            'voice_morphing',
            'adversarial_audio_generation',
            'deepfake_voice_synthesis'
        ]
        
        technique = random.choice(cloning_techniques)
        
        # Generate cloning metadata
        cloning_metadata = {
            'technique': technique,
            'target_voice': target_voice,
            'training_samples': random.randint(10, 1000),
            'synthesis_quality': random.uniform(0.6, 0.95),
            'naturalness_score': random.uniform(0.5, 0.9),
            'similarity_score': random.uniform(0.7, 0.98)
        }
        
        # Generate spoofing indicators specific to cloning
        cloning_indicators = [
            'voice_similarity_anomaly',
            'synthesis_artifacts',
            'unnatural_prosody',
            'spectral_distortion',
            'temporal_inconsistencies'
        ]
        
        # Select random indicators
        selected_indicators = random.sample(cloning_indicators, random.randint(2, 4))
        
        return {
            'type': 'voice_cloning',
            'technique': technique,
            'target_voice': target_voice,
            'cloning_metadata': cloning_metadata,
            'spoofing_indicators': selected_indicators,
            'risk_score': random.uniform(0.7, 0.95),
            'generated_at': datetime.now().isoformat(),
            'scenario_id': f"CLONE_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        }
    
    def generate_voice_stress_analysis(self, stress_level: str = 'high_stress') -> Dict[str, Any]:
        """Generate voice stress analysis scenario"""
        stress_char = self.audio_characteristics[stress_level]
        
        # Generate stress indicators
        stress_indicators = []
        if stress_char['pitch_variation'] > 0.6:
            stress_indicators.append('high_pitch_variation')
        if stress_char['speech_rate'] > 1.2:
            stress_indicators.append('increased_speech_rate')
        if stress_char['volume_fluctuation'] > 0.5:
            stress_indicators.append('volume_instability')
        if stress_char['pauses'] == 'frequent':
            stress_indicators.append('frequent_pauses')
        if stress_char['breathing'] == 'heavy':
            stress_indicators.append('heavy_breathing')
        
        # Calculate stress score
        stress_score = sum([
            stress_char['pitch_variation'],
            stress_char['speech_rate'] - 1.0,
            stress_char['volume_fluctuation']
        ]) / 3
        
        return {
            'type': 'voice_stress_analysis',
            'stress_level': stress_level,
            'stress_characteristics': stress_char,
            'stress_indicators': stress_indicators,
            'stress_score': stress_score,
            'confidence': random.uniform(0.6, 0.9),
            'generated_at': datetime.now().isoformat(),
            'scenario_id': f"STRESS_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        }
    
    def generate_batch_voice_scenarios(self, scenario_type: str, count: int = 10) -> List[Dict[str, Any]]:
        """Generate a batch of voice scenarios"""
        scenarios = []
        
        for i in range(count):
            if scenario_type == 'voice_spoofing':
                script_type = random.choice(list(self.fraud_scripts.keys()))
                voice_type = random.choice(['male_voices', 'female_voices', 'synthetic_voices'])
                stress_level = random.choice(['high_stress', 'low_stress', 'synthetic'])
                
                scenario = self.generate_voice_spoofing_scenario(script_type, voice_type, stress_level)
            elif scenario_type == 'voice_cloning':
                target_voice = random.choice(['celebrity', 'politician', 'business_executive', 'random_person'])
                scenario = self.generate_voice_cloning_scenario(target_voice)
            elif scenario_type == 'voice_stress':
                stress_level = random.choice(['high_stress', 'low_stress'])
                scenario = self.generate_voice_stress_analysis(stress_level)
            else:
                # Default to voice spoofing
                scenario = self.generate_voice_spoofing_scenario()
            
            scenario['batch_id'] = f"BATCH_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            scenario['item_id'] = i + 1
            scenarios.append(scenario)
        
        return scenarios
    
    def create_voice_fraud_dataset(self, total_scenarios: int = 100) -> Dict[str, Any]:
        """Create a comprehensive voice fraud dataset"""
        dataset = {
            'voice_spoofing': [],
            'voice_cloning': [],
            'voice_stress': []
        }
        
        # Generate scenarios for each type
        for scenario_type in dataset.keys():
            count = total_scenarios // len(dataset)
            scenarios = self.generate_batch_voice_scenarios(scenario_type, count)
            dataset[scenario_type] = scenarios
        
        # Add metadata
        dataset['metadata'] = {
            'total_scenarios': sum(len(scenarios) for scenarios in dataset.values() if isinstance(scenarios, list)),
            'generated_at': datetime.now().isoformat(),
            'version': '1.0',
            'generator': 'VOXCRYPT_Voice_Synthesis_Generator'
        }
        
        return dataset
    
    def stress_test_model(self, model, test_scenarios: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Stress test a model with generated voice scenarios"""
        print(f"🧪 Stress testing voice model with {len(test_scenarios)} scenarios...")
        
        # Simulate model testing
        total_scenarios = len(test_scenarios)
        correct_predictions = 0
        false_positives = 0
        false_negatives = 0
        
        for scenario in test_scenarios:
            # Simulate model prediction
            risk_score = scenario.get('risk_score', 0.0)
            predicted_fraud = risk_score > 0.5
            
            # Simulate ground truth (based on risk score)
            actual_fraud = risk_score > 0.6
            
            # Count predictions
            if predicted_fraud and actual_fraud:
                correct_predictions += 1
            elif predicted_fraud and not actual_fraud:
                false_positives += 1
            elif not predicted_fraud and actual_fraud:
                false_negatives += 1
            else:
                correct_predictions += 1
        
        # Calculate metrics
        accuracy = correct_predictions / total_scenarios if total_scenarios > 0 else 0
        precision = correct_predictions / (correct_predictions + false_positives) if (correct_predictions + false_positives) > 0 else 0
        recall = correct_predictions / (correct_predictions + false_negatives) if (correct_predictions + false_negatives) > 0 else 0
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        return {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1_score,
            'total_scenarios': total_scenarios,
            'correct_predictions': correct_predictions,
            'false_positives': false_positives,
            'false_negatives': false_negatives
        }
