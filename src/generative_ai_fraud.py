"""
VOXCRYPT Generative AI Fraud Scenario Generator
Creates synthetic fraud cases for training and stress testing
"""

import numpy as np
import random
import json
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
from PIL import Image, ImageDraw, ImageFont
import io
import base64
import os

class VOXCRYPTGenerativeAI:
    """Generative AI system for creating synthetic fraud scenarios"""
    
    def __init__(self):
        self.fraud_patterns = self._load_fraud_patterns()
        self.voice_templates = self._load_voice_templates()
        self.id_templates = self._load_id_templates()
        self.transaction_patterns = self._load_transaction_patterns()
        
    def _load_fraud_patterns(self) -> Dict[str, List[str]]:
        """Load common fraud patterns and keywords"""
        return {
            'phishing_keywords': [
                'urgent', 'immediate', 'verify', 'suspended', 'expired',
                'security', 'breach', 'unauthorized', 'locked', 'frozen',
                'debit', 'credit', 'cvv', 'ssn', 'pin', 'password'
            ],
            'voice_spoofing_indicators': [
                'robotic', 'artificial', 'synthesized', 'cloned',
                'deepfake', 'voice_mimic', 'speech_synthesis'
            ],
            'document_forgery_signs': [
                'blurred_text', 'inconsistent_fonts', 'color_mismatch',
                'pixelated_edges', 'watermark_issues', 'signature_anomaly'
            ],
            'transaction_red_flags': [
                'rapid_succession', 'round_amounts', 'off_hours',
                'unusual_location', 'high_value', 'international'
            ]
        }
    
    def _load_voice_templates(self) -> Dict[str, Any]:
        """Load voice synthesis templates"""
        return {
            'stress_patterns': {
                'high_stress': {'pitch_variation': 0.8, 'speech_rate': 1.3, 'volume_fluctuation': 0.7},
                'low_stress': {'pitch_variation': 0.3, 'speech_rate': 0.9, 'volume_fluctuation': 0.2},
                'normal': {'pitch_variation': 0.5, 'speech_rate': 1.0, 'volume_fluctuation': 0.4}
            },
            'spoofing_techniques': [
                'voice_cloning', 'text_to_speech', 'voice_conversion',
                'neural_voice_synthesis', 'adversarial_audio'
            ]
        }
    
    def _load_id_templates(self) -> Dict[str, Any]:
        """Load ID document templates"""
        return {
            'document_types': ['drivers_license', 'passport', 'national_id', 'credit_card'],
            'security_features': [
                'hologram', 'watermark', 'microprint', 'uv_ink',
                'security_thread', 'guilloche_pattern', 'barcode'
            ],
            'forgery_techniques': [
                'photoshop_editing', 'template_modification', 'color_manipulation',
                'font_replacement', 'signature_forgery', 'date_alteration'
            ]
        }
    
    def _load_transaction_patterns(self) -> Dict[str, Any]:
        """Load transaction laundering patterns"""
        return {
            'laundering_techniques': [
                'smurfing', 'structuring', 'layering', 'integration',
                'shell_companies', 'offshore_accounts', 'cryptocurrency'
            ],
            'suspicious_patterns': [
                'rapid_small_transactions', 'round_amounts', 'off_hours_activity',
                'unusual_geographic_patterns', 'high_value_transfers'
            ]
        }
    
    def generate_synthetic_fraud_scenarios(self, scenario_type: str, count: int = 5) -> List[Dict[str, Any]]:
        """Generate synthetic fraud scenarios"""
        scenarios = []
        
        for i in range(count):
            if scenario_type == 'phishing_email':
                scenarios.append(self._generate_phishing_email())
            elif scenario_type == 'voice_spoofing':
                scenarios.append(self._generate_voice_spoofing())
            elif scenario_type == 'fake_id':
                scenarios.append(self._generate_fake_id())
            elif scenario_type == 'transaction_laundering':
                scenarios.append(self._generate_transaction_laundering())
            elif scenario_type == 'multimodal_fraud':
                scenarios.append(self._generate_multimodal_fraud())
            else:
                scenarios.append(self._generate_random_fraud())
        
        return scenarios
    
    def _generate_phishing_email(self) -> Dict[str, Any]:
        """Generate synthetic phishing email"""
        templates = [
            "URGENT: Your account has been {action}. Click here to {verify_action} immediately.",
            "Security Alert: Unauthorized access detected. Verify your {account_type} now.",
            "Account Suspended: {reason}. Click to restore access within 24 hours.",
            "Payment Required: Your {service} subscription expired. Update payment info.",
            "Congratulations! You've won {prize}. Claim now by providing your {personal_info}."
        ]
        
        actions = ['suspended', 'locked', 'compromised', 'flagged', 'restricted']
        verify_actions = ['verify', 'confirm', 'validate', 'authenticate', 'restore']
        account_types = ['banking', 'email', 'social media', 'payment', 'crypto']
        reasons = ['suspicious activity', 'security breach', 'policy violation', 'fraudulent activity']
        services = ['Netflix', 'Spotify', 'Amazon Prime', 'Microsoft 365', 'Adobe Creative']
        prizes = ['$1000', 'iPhone 15', 'MacBook Pro', 'Tesla Model 3', 'vacation package']
        personal_infos = ['SSN', 'credit card number', 'bank account', 'driver\'s license', 'passport']
        
        template = random.choice(templates)
        email_content = template.format(
            action=random.choice(actions),
            verify_action=random.choice(verify_actions),
            account_type=random.choice(account_types),
            reason=random.choice(reasons),
            service=random.choice(services),
            prize=random.choice(prizes),
            personal_info=random.choice(personal_infos)
        )
        
        # Add urgency indicators
        urgency_indicators = ['URGENT', 'IMMEDIATE', 'ASAP', 'NOW', 'TODAY']
        if random.random() < 0.7:
            email_content = f"{random.choice(urgency_indicators)}: {email_content}"
        
        # Add suspicious links
        suspicious_domains = ['secure-bank-verify.com', 'account-update-now.net', 'urgent-action-required.org']
        if random.random() < 0.8:
            email_content += f"\n\nClick here: https://{random.choice(suspicious_domains)}/verify"
        
        return {
            'type': 'phishing_email',
            'content': email_content,
            'risk_score': random.uniform(0.7, 0.95),
            'fraud_indicators': self._extract_fraud_indicators(email_content),
            'generated_at': datetime.now().isoformat(),
            'scenario_id': f"PHISH_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{random.randint(1000, 9999)}"
        }
    
    def _generate_voice_spoofing(self) -> Dict[str, Any]:
        """Generate synthetic voice spoofing scenario"""
        voice_scenarios = [
            "This is your bank calling about suspicious activity on your account.",
            "I'm calling from tech support about your computer being infected.",
            "Your insurance claim has been approved, but we need verification.",
            "This is the IRS calling about your tax return discrepancy.",
            "Your credit card has been compromised. We need to verify your identity."
        ]
        
        scenario = random.choice(voice_scenarios)
        
        # Add voice characteristics
        voice_characteristics = {
            'pitch_variation': random.uniform(0.1, 0.9),
            'speech_rate': random.uniform(0.7, 1.5),
            'volume_fluctuation': random.uniform(0.2, 0.8),
            'background_noise': random.uniform(0.1, 0.6),
            'clarity_score': random.uniform(0.3, 0.9)
        }
        
        # Determine if it's likely spoofed
        spoofing_indicators = []
        if voice_characteristics['pitch_variation'] > 0.7:
            spoofing_indicators.append('excessive_pitch_variation')
        if voice_characteristics['speech_rate'] < 0.8 or voice_characteristics['speech_rate'] > 1.3:
            spoofing_indicators.append('unnatural_speech_rate')
        if voice_characteristics['clarity_score'] < 0.5:
            spoofing_indicators.append('poor_audio_quality')
        
        return {
            'type': 'voice_spoofing',
            'transcript': scenario,
            'voice_characteristics': voice_characteristics,
            'spoofing_indicators': spoofing_indicators,
            'risk_score': random.uniform(0.6, 0.9),
            'generated_at': datetime.now().isoformat(),
            'scenario_id': f"VOICE_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{random.randint(1000, 9999)}"
        }
    
    def _generate_fake_id(self) -> Dict[str, Any]:
        """Generate synthetic fake ID scenario"""
        document_types = ['drivers_license', 'passport', 'national_id', 'credit_card']
        doc_type = random.choice(document_types)
        
        # Generate fake personal info
        fake_info = {
            'name': f"{random.choice(['John', 'Jane', 'Mike', 'Sarah', 'David'])} {random.choice(['Smith', 'Johnson', 'Williams', 'Brown', 'Jones'])}",
            'dob': f"{random.randint(1970, 2000)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
            'id_number': f"{random.randint(100000000, 999999999)}",
            'address': f"{random.randint(100, 9999)} {random.choice(['Main', 'Oak', 'Pine', 'Elm', 'Cedar'])} St",
            'expiry_date': f"{random.randint(2025, 2030)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
        }
        
        # Generate forgery indicators
        forgery_indicators = []
        if random.random() < 0.3:
            forgery_indicators.append('inconsistent_fonts')
        if random.random() < 0.4:
            forgery_indicators.append('color_mismatch')
        if random.random() < 0.2:
            forgery_indicators.append('blurred_text')
        if random.random() < 0.3:
            forgery_indicators.append('pixelated_edges')
        if random.random() < 0.25:
            forgery_indicators.append('watermark_issues')
        
        # Generate synthetic image (placeholder)
        image_metadata = {
            'width': 400,
            'height': 250,
            'format': 'PNG',
            'forgery_confidence': random.uniform(0.6, 0.95),
            'tampering_detected': len(forgery_indicators) > 0
        }
        
        return {
            'type': 'fake_id',
            'document_type': doc_type,
            'personal_info': fake_info,
            'forgery_indicators': forgery_indicators,
            'image_metadata': image_metadata,
            'risk_score': random.uniform(0.7, 0.95),
            'generated_at': datetime.now().isoformat(),
            'scenario_id': f"ID_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{random.randint(1000, 9999)}"
        }
    
    def _generate_transaction_laundering(self) -> Dict[str, Any]:
        """Generate synthetic transaction laundering scenario"""
        laundering_techniques = ['smurfing', 'structuring', 'layering', 'integration']
        technique = random.choice(laundering_techniques)
        
        # Generate transaction pattern
        transactions = []
        base_amount = random.randint(100, 1000)
        num_transactions = random.randint(5, 20)
        
        for i in range(num_transactions):
            # Create structured amounts (just under reporting threshold)
            amount = random.randint(900, 999) if technique == 'structuring' else random.randint(50, 500)
            
            transaction = {
                'amount': amount,
                'timestamp': (datetime.now() - timedelta(hours=random.randint(0, 24))).isoformat(),
                'merchant': random.choice(['Gas Station', 'Grocery Store', 'Restaurant', 'Online Store', 'ATM']),
                'location': random.choice(['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']),
                'method': random.choice(['Credit Card', 'Debit Card', 'Cash', 'Wire Transfer', 'Cryptocurrency'])
            }
            transactions.append(transaction)
        
        # Calculate risk indicators
        total_amount = sum(t['amount'] for t in transactions)
        avg_amount = total_amount / len(transactions)
        time_span = (datetime.fromisoformat(transactions[0]['timestamp']) - 
                    datetime.fromisoformat(transactions[-1]['timestamp'])).total_seconds() / 3600
        
        risk_indicators = []
        if avg_amount > 800:
            risk_indicators.append('high_average_amount')
        if time_span < 24:
            risk_indicators.append('rapid_succession')
        if len(set(t['merchant'] for t in transactions)) < 3:
            risk_indicators.append('limited_merchant_diversity')
        if len(set(t['location'] for t in transactions)) > 5:
            risk_indicators.append('geographic_dispersion')
        
        return {
            'type': 'transaction_laundering',
            'technique': technique,
            'transactions': transactions,
            'total_amount': total_amount,
            'risk_indicators': risk_indicators,
            'risk_score': random.uniform(0.6, 0.9),
            'generated_at': datetime.now().isoformat(),
            'scenario_id': f"TX_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{random.randint(1000, 9999)}"
        }
    
    def _generate_multimodal_fraud(self) -> Dict[str, Any]:
        """Generate complex multimodal fraud scenario"""
        # Combine multiple fraud types
        text_fraud = self._generate_phishing_email()
        voice_fraud = self._generate_voice_spoofing()
        id_fraud = self._generate_fake_id()
        
        # Create coordinated attack scenario
        attack_scenario = {
            'type': 'multimodal_fraud',
            'attack_vector': 'coordinated_phishing_with_voice_spoofing',
            'components': {
                'phishing_email': text_fraud,
                'voice_call': voice_fraud,
                'fake_document': id_fraud
            },
            'coordination_indicators': [
                'matching_urgency_language',
                'consistent_personal_info',
                'synchronized_timing',
                'cross_modal_verification_attempts'
            ],
            'risk_score': random.uniform(0.8, 0.98),
            'complexity_score': random.uniform(0.7, 0.95),
            'generated_at': datetime.now().isoformat(),
            'scenario_id': f"MULTI_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{random.randint(1000, 9999)}"
        }
        
        return attack_scenario
    
    def _generate_random_fraud(self) -> Dict[str, Any]:
        """Generate random fraud scenario"""
        fraud_types = ['phishing_email', 'voice_spoofing', 'fake_id', 'transaction_laundering']
        fraud_type = random.choice(fraud_types)
        
        if fraud_type == 'phishing_email':
            return self._generate_phishing_email()
        elif fraud_type == 'voice_spoofing':
            return self._generate_voice_spoofing()
        elif fraud_type == 'fake_id':
            return self._generate_fake_id()
        else:
            return self._generate_transaction_laundering()
    
    def _extract_fraud_indicators(self, text: str) -> List[str]:
        """Extract fraud indicators from text"""
        indicators = []
        text_lower = text.lower()
        
        for category, keywords in self.fraud_patterns.items():
            for keyword in keywords:
                if keyword in text_lower:
                    indicators.append(f"{category}:{keyword}")
        
        return indicators
    
    def generate_training_dataset(self, total_scenarios: int = 100) -> Dict[str, Any]:
        """Generate comprehensive training dataset"""
        dataset = {
            'phishing_emails': [],
            'voice_spoofing': [],
            'fake_ids': [],
            'transaction_laundering': [],
            'multimodal_fraud': []
        }
        
        # Generate scenarios for each type
        for fraud_type in dataset.keys():
            count = total_scenarios // len(dataset)
            if fraud_type == 'multimodal_fraud':
                count = count // 2  # Fewer multimodal scenarios (more complex)
            
            scenarios = self.generate_synthetic_fraud_scenarios(fraud_type, count)
            dataset[fraud_type] = scenarios
        
        # Add metadata
        dataset['metadata'] = {
            'total_scenarios': sum(len(scenarios) for scenarios in dataset.values() if isinstance(scenarios, list)),
            'generated_at': datetime.now().isoformat(),
            'version': '1.0',
            'generator': 'VOXCRYPT_Generative_AI'
        }
        
        return dataset
    
    def stress_test_model(self, model, test_scenarios: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Stress test a fraud detection model with synthetic scenarios"""
        results = {
            'total_scenarios': len(test_scenarios),
            'total_tests': len(test_scenarios),
            'correct_predictions': 0,
            'false_positives': 0,
            'false_negatives': 0,
            'accuracy': 0.0,
            'precision': 0.0,
            'recall': 0.0,
            'f1_score': 0.0,
            'detailed_results': []
        }
        
        for scenario in test_scenarios:
            # Simulate model prediction (replace with actual model call)
            predicted_risk = random.uniform(0.0, 1.0)
            actual_risk = scenario.get('risk_score', 0.5)
            
            # Determine if prediction is correct
            predicted_fraud = predicted_risk > 0.5
            actual_fraud = actual_risk > 0.5
            
            if predicted_fraud == actual_fraud:
                results['correct_predictions'] += 1
            elif predicted_fraud and not actual_fraud:
                results['false_positives'] += 1
            else:
                results['false_negatives'] += 1
            
            results['detailed_results'].append({
                'scenario_id': scenario.get('scenario_id', 'unknown'),
                'predicted_risk': predicted_risk,
                'actual_risk': actual_risk,
                'correct': predicted_fraud == actual_fraud
            })
        
        # Calculate metrics with zero-division protection
        results['accuracy'] = results['correct_predictions'] / results['total_tests'] if results['total_tests'] > 0 else 0.0
        
        if results['correct_predictions'] + results['false_positives'] > 0:
            results['precision'] = results['correct_predictions'] / (results['correct_predictions'] + results['false_positives'])
        else:
            results['precision'] = 0.0
        
        if results['correct_predictions'] + results['false_negatives'] > 0:
            results['recall'] = results['correct_predictions'] / (results['correct_predictions'] + results['false_negatives'])
        else:
            results['recall'] = 0.0
        
        if results['precision'] + results['recall'] > 0:
            results['f1_score'] = 2 * (results['precision'] * results['recall']) / (results['precision'] + results['recall'])
        else:
            results['f1_score'] = 0.0
        
        return results
