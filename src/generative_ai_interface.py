"""
VOXCRYPT Generative AI Interface
Main interface for all generative AI fraud scenario generation
"""

import json
import random
from datetime import datetime
from typing import Dict, List, Any, Optional
import os

from generative_ai_fraud import VOXCRYPTGenerativeAI
from gan_image_generator import VOXCRYPTGANImageGenerator
from voice_synthesis_generator import VOXCRYPTVoiceSynthesisGenerator
from transaction_pattern_generator import VOXCRYPTTransactionPatternGenerator

class VOXCRYPTGenerativeAIInterface:
    """Main interface for VOXCRYPT Generative AI system"""
    
    def __init__(self):
        self.fraud_generator = VOXCRYPTGenerativeAI()
        self.image_generator = VOXCRYPTGANImageGenerator()
        self.voice_generator = VOXCRYPTVoiceSynthesisGenerator()
        self.transaction_generator = VOXCRYPTTransactionPatternGenerator()
        
        # Create output directory
        self.output_dir = "generated_fraud_data"
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_comprehensive_dataset(self, total_scenarios: int = 500) -> Dict[str, Any]:
        """Generate a comprehensive fraud dataset using all generators"""
        print(f"🚀 Generating comprehensive fraud dataset with {total_scenarios} scenarios...")
        
        # Calculate distribution
        text_scenarios = total_scenarios // 4
        image_scenarios = total_scenarios // 4
        voice_scenarios = total_scenarios // 4
        transaction_scenarios = total_scenarios // 4
        
        # Generate scenarios from each generator
        print("📝 Generating text fraud scenarios...")
        text_data = self.fraud_generator.generate_training_dataset(text_scenarios)
        
        print("🖼️ Generating image fraud scenarios...")
        image_data = self.image_generator.create_forgery_dataset(image_scenarios)
        
        print("🎤 Generating voice fraud scenarios...")
        voice_data = self.voice_generator.create_voice_fraud_dataset(voice_scenarios)
        
        print("💳 Generating transaction fraud scenarios...")
        transaction_data = self.transaction_generator.create_laundering_dataset(transaction_scenarios)
        
        # Combine all data
        comprehensive_dataset = {
            'text_fraud': text_data,
            'image_fraud': image_data,
            'voice_fraud': voice_data,
            'transaction_fraud': transaction_data,
            'metadata': {
                'total_scenarios': total_scenarios,
                'generated_at': datetime.now().isoformat(),
                'version': '1.0',
                'generator': 'VOXCRYPT_Comprehensive_Generative_AI',
                'components': {
                    'text_generator': 'VOXCRYPTGenerativeAI',
                    'image_generator': 'VOXCRYPTGANImageGenerator',
                    'voice_generator': 'VOXCRYPTVoiceSynthesisGenerator',
                    'transaction_generator': 'VOXCRYPTTransactionPatternGenerator'
                }
            }
        }
        
        # Save dataset
        self._save_dataset(comprehensive_dataset, 'comprehensive_fraud_dataset.json')
        
        print(f"✅ Generated comprehensive dataset with {total_scenarios} scenarios!")
        return comprehensive_dataset
    
    def generate_specific_scenario(self, scenario_type: str, count: int = 10, 
                                 **kwargs) -> Dict[str, Any]:
        """Generate specific type of fraud scenario"""
        print(f"🎯 Generating {count} {scenario_type} scenarios...")
        
        if scenario_type == 'phishing_email':
            scenarios = self.fraud_generator.generate_synthetic_fraud_scenarios('phishing_email', count)
        elif scenario_type == 'voice_spoofing':
            scenarios = self.voice_generator.generate_batch_voice_scenarios('voice_spoofing', count)
        elif scenario_type == 'fake_id':
            scenarios = self.image_generator.generate_batch_documents('drivers_license', count, 
                                                                    kwargs.get('forgery_level', 'moderate'))
        elif scenario_type == 'transaction_laundering':
            scenarios = self.transaction_generator.generate_batch_laundering_scenarios(count)
        elif scenario_type == 'multimodal_fraud':
            scenarios = self.fraud_generator.generate_synthetic_fraud_scenarios('multimodal_fraud', count)
        else:
            raise ValueError(f"Unknown scenario type: {scenario_type}")
        
        # Save specific dataset
        dataset = {
            'scenarios': scenarios,
            'metadata': {
                'scenario_type': scenario_type,
                'count': len(scenarios),
                'generated_at': datetime.now().isoformat(),
                'version': '1.0',
                'generator': 'VOXCRYPT_Generative_AI_Interface'
            }
        }
        
        filename = f"{scenario_type}_scenarios.json"
        self._save_dataset(dataset, filename)
        
        print(f"✅ Generated {len(scenarios)} {scenario_type} scenarios!")
        return dataset
    
    def stress_test_models(self, models: Dict[str, Any], test_scenarios: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Stress test multiple models with generated scenarios"""
        print("🧪 Stress testing models with generated scenarios...")
        
        # Safety check: if no scenarios provided, return empty results
        if not test_scenarios:
            print("⚠️ Warning: No test scenarios provided for stress testing")
            return {
                model_name: {
                    'total_scenarios': 0,
                    'accuracy': 0.0,
                    'precision': 0.0,
                    'recall': 0.0,
                    'f1_score': 0.0,
                    'correct_predictions': 0,
                    'false_positives': 0,
                    'false_negatives': 0
                }
                for model_name in models.keys()
            }
        
        results = {}
        
        for model_name, model in models.items():
            print(f"Testing {model_name}...")
            
            try:
                if model_name == 'fraud_detection':
                    # Test with text and multimodal scenarios
                    text_scenarios = [s for s in test_scenarios if s.get('type') in ['phishing_email', 'multimodal_fraud']]
                    # If no matching scenarios, use all scenarios for testing
                    if not text_scenarios:
                        text_scenarios = test_scenarios
                    result = self.fraud_generator.stress_test_model(model, text_scenarios)
                elif model_name == 'image_analysis':
                    # Test with image scenarios
                    image_scenarios = [s for s in test_scenarios if s.get('type') == 'fake_id']
                    # If no image scenarios, use all scenarios for testing
                    if not image_scenarios:
                        image_scenarios = test_scenarios
                    result = self.image_generator.stress_test_model(model, image_scenarios)
                elif model_name == 'voice_analysis':
                    # Test with voice scenarios
                    voice_scenarios = [s for s in test_scenarios if s.get('type') in ['voice_spoofing', 'voice_cloning']]
                    # If no voice scenarios, use all scenarios for testing
                    if not voice_scenarios:
                        voice_scenarios = test_scenarios
                    result = self.voice_generator.stress_test_model(model, voice_scenarios)
                elif model_name == 'transaction_analysis':
                    # Test with transaction scenarios
                    transaction_scenarios = [s for s in test_scenarios if s.get('type') == 'transaction_laundering']
                    # If no transaction scenarios, use all scenarios for testing
                    if not transaction_scenarios:
                        transaction_scenarios = test_scenarios
                    result = self.transaction_generator.stress_test_model(model, transaction_scenarios)
                else:
                    # Generic test
                    result = self.fraud_generator.stress_test_model(model, test_scenarios)
                
                results[model_name] = result
            except Exception as e:
                print(f"⚠️ Error testing {model_name}: {str(e)}")
                results[model_name] = {
                    'total_scenarios': 0,
                    'accuracy': 0.0,
                    'precision': 0.0,
                    'recall': 0.0,
                    'f1_score': 0.0,
                    'correct_predictions': 0,
                    'false_positives': 0,
                    'false_negatives': 0,
                    'error': str(e)
                }
        
        # Save stress test results
        self._save_dataset(results, 'stress_test_results.json')
        
        print("✅ Stress testing completed!")
        return results
    
    def generate_training_data(self, model_type: str, data_size: int = 1000) -> Dict[str, Any]:
        """Generate training data for specific model types"""
        print(f"🎓 Generating training data for {model_type} model...")
        
        if model_type == 'text_fraud_detection':
            # Generate text-based fraud scenarios
            scenarios = self.fraud_generator.generate_synthetic_fraud_scenarios('phishing_email', data_size)
            training_data = {
                'scenarios': scenarios,
                'features': self._extract_text_features(scenarios),
                'labels': [1 if s['risk_score'] > 0.5 else 0 for s in scenarios]
            }
        elif model_type == 'image_forgery_detection':
            # Generate image forgery scenarios
            scenarios = self.image_generator.generate_batch_documents('drivers_license', data_size, 'moderate')
            training_data = {
                'scenarios': scenarios,
                'features': self._extract_image_features(scenarios),
                'labels': [1 if s['metadata']['forgery_confidence'] > 0.5 else 0 for s in scenarios]
            }
        elif model_type == 'voice_spoofing_detection':
            # Generate voice spoofing scenarios
            scenarios = self.voice_generator.generate_batch_voice_scenarios('voice_spoofing', data_size)
            training_data = {
                'scenarios': scenarios,
                'features': self._extract_voice_features(scenarios),
                'labels': [1 if s['risk_score'] > 0.5 else 0 for s in scenarios]
            }
        elif model_type == 'transaction_laundering_detection':
            # Generate transaction laundering scenarios
            scenarios = self.transaction_generator.generate_batch_laundering_scenarios(data_size)
            training_data = {
                'scenarios': scenarios,
                'features': self._extract_transaction_features(scenarios),
                'labels': [1 if s['risk_score'] > 0.5 else 0 for s in scenarios]
            }
        else:
            raise ValueError(f"Unknown model type: {model_type}")
        
        # Save training data
        filename = f"{model_type}_training_data.json"
        self._save_dataset(training_data, filename)
        
        print(f"✅ Generated training data for {model_type}!")
        return training_data
    
    def _extract_text_features(self, scenarios: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Extract features from text scenarios"""
        features = []
        
        for scenario in scenarios:
            text = scenario.get('content', '')
            
            # Basic text features
            feature = {
                'text_length': len(text),
                'word_count': len(text.split()),
                'sentence_count': len(text.split('.')),
                'has_urgency': any(word in text.lower() for word in ['urgent', 'immediate', 'asap']),
                'has_financial': any(word in text.lower() for word in ['bank', 'account', 'money', 'payment']),
                'has_personal': any(word in text.lower() for word in ['ssn', 'cvv', 'pin', 'password']),
                'has_links': 'http' in text.lower(),
                'has_phone': any(char.isdigit() for char in text),
                'risk_score': scenario.get('risk_score', 0.0)
            }
            
            features.append(feature)
        
        return features
    
    def _extract_image_features(self, scenarios: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Extract features from image scenarios"""
        features = []
        
        for scenario in scenarios:
            metadata = scenario.get('metadata', {})
            
            # Image features
            feature = {
                'width': metadata.get('dimensions', {}).get('width', 0),
                'height': metadata.get('dimensions', {}).get('height', 0),
                'forgery_confidence': metadata.get('forgery_confidence', 0.0),
                'quality_score': metadata.get('quality_score', 0.0),
                'authenticity_score': metadata.get('authenticity_score', 0.0),
                'tampering_indicators_count': len(metadata.get('tampering_indicators', [])),
                'has_color_manipulation': 'color_manipulation' in metadata.get('tampering_indicators', []),
                'has_blur_artifacts': 'blur_artifacts' in metadata.get('tampering_indicators', []),
                'has_noise_patterns': 'noise_patterns' in metadata.get('tampering_indicators', [])
            }
            
            features.append(feature)
        
        return features
    
    def _extract_voice_features(self, scenarios: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Extract features from voice scenarios"""
        features = []
        
        for scenario in scenarios:
            voice_char = scenario.get('voice_characteristics', {})
            stress_char = scenario.get('stress_characteristics', {})
            audio_meta = scenario.get('audio_metadata', {})
            
            # Voice features
            feature = {
                'pitch_range_min': voice_char.get('pitch_range', [0, 0])[0],
                'pitch_range_max': voice_char.get('pitch_range', [0, 0])[1],
                'vocal_tract': voice_char.get('vocal_tract', 'unknown'),
                'resonance': voice_char.get('resonance', 'unknown'),
                'pitch_variation': stress_char.get('pitch_variation', 0.0),
                'speech_rate': stress_char.get('speech_rate', 1.0),
                'volume_fluctuation': stress_char.get('volume_fluctuation', 0.0),
                'spoofing_indicators_count': len(scenario.get('spoofing_indicators', [])),
                'duration': audio_meta.get('duration', 0.0),
                'clarity': audio_meta.get('voice_quality', {}).get('clarity', 0.0),
                'naturalness': audio_meta.get('voice_quality', {}).get('naturalness', 0.0),
                'risk_score': scenario.get('risk_score', 0.0)
            }
            
            features.append(feature)
        
        return features
    
    def _extract_transaction_features(self, scenarios: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Extract features from transaction scenarios"""
        features = []
        
        for scenario in scenarios:
            transactions = scenario.get('transactions', [])
            risk_indicators = scenario.get('risk_indicators', [])
            
            if not transactions:
                continue
            
            # Transaction features
            amounts = [t['amount'] for t in transactions]
            feature = {
                'transaction_count': len(transactions),
                'total_amount': sum(amounts),
                'avg_amount': sum(amounts) / len(amounts),
                'max_amount': max(amounts),
                'min_amount': min(amounts),
                'amount_std': self._calculate_std(amounts),
                'unique_merchants': len(set(t['merchant'] for t in transactions)),
                'unique_locations': len(set(t['location'] for t in transactions)),
                'unique_payment_methods': len(set(t['payment_method'] for t in transactions)),
                'high_risk_transactions': sum(1 for t in transactions if t['risk_level'] == 'high'),
                'risk_indicators_count': len(risk_indicators),
                'technique': scenario.get('technique', 'unknown'),
                'risk_score': scenario.get('risk_score', 0.0)
            }
            
            features.append(feature)
        
        return features
    
    def _calculate_std(self, values: List[float]) -> float:
        """Calculate standard deviation"""
        if len(values) < 2:
            return 0.0
        
        mean = sum(values) / len(values)
        variance = sum((x - mean) ** 2 for x in values) / len(values)
        return variance ** 0.5
    
    def _save_dataset(self, dataset: Dict[str, Any], filename: str) -> str:
        """Save dataset to file"""
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(dataset, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Dataset saved to: {filepath}")
        return filepath
    
    def get_dataset_summary(self, dataset: Dict[str, Any]) -> Dict[str, Any]:
        """Get summary statistics for a dataset"""
        summary = {
            'total_scenarios': 0,
            'scenario_types': {},
            'risk_distribution': {'low': 0, 'medium': 0, 'high': 0},
            'generation_time': dataset.get('metadata', {}).get('generated_at', 'unknown')
        }
        
        # Count scenarios by type
        if 'scenarios' in dataset:
            scenarios = dataset['scenarios']
            summary['total_scenarios'] = len(scenarios)
            
            for scenario in scenarios:
                scenario_type = scenario.get('type', 'unknown')
                summary['scenario_types'][scenario_type] = summary['scenario_types'].get(scenario_type, 0) + 1
                
                # Risk distribution
                risk_score = scenario.get('risk_score', 0.0)
                if risk_score < 0.3:
                    summary['risk_distribution']['low'] += 1
                elif risk_score < 0.7:
                    summary['risk_distribution']['medium'] += 1
                else:
                    summary['risk_distribution']['high'] += 1
        
        return summary
    
    def generate_demo_scenarios(self) -> Dict[str, Any]:
        """Generate a small set of demo scenarios for testing"""
        print("🎭 Generating demo scenarios...")
        
        demo_scenarios = {
            'phishing_email': self.fraud_generator.generate_synthetic_fraud_scenarios('phishing_email', 3),
            'voice_spoofing': self.voice_generator.generate_batch_voice_scenarios('voice_spoofing', 3),
            'fake_id': self.image_generator.generate_batch_documents('drivers_license', 3, 'moderate'),
            'transaction_laundering': self.transaction_generator.generate_batch_laundering_scenarios(3),
            'multimodal_fraud': self.fraud_generator.generate_synthetic_fraud_scenarios('multimodal_fraud', 2)
        }
        
        # Save demo scenarios
        self._save_dataset(demo_scenarios, 'demo_scenarios.json')
        
        print("✅ Demo scenarios generated!")
        return demo_scenarios
