"""
VOXCRYPT Main Application
Multimodal banking fraud detection system with training and API deployment
"""

import os
import sys
import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Union
import warnings
warnings.filterwarnings('ignore')

# Import our processors
from nlp_processor import NLPProcessor
from audio_processor import AudioProcessor
from vision_processor import VisionProcessor

# Flask API imports
from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import base64
import io

# Data generation imports
import random
import string

class VOXCRYPTSystem:
    """
    Main VOXCRYPT system that orchestrates all processors
    """
    
    def __init__(self):
        self.nlp_processor = NLPProcessor()
        self.audio_processor = AudioProcessor()
        self.vision_processor = VisionProcessor()
        
        self.is_trained = False
        self.models_path = "models"
        
        # Create models directory
        os.makedirs(self.models_path, exist_ok=True)
        
        # System configuration
        self.config = {
            'fraud_threshold': 0.7,
            'confidence_threshold': 0.6,
            'max_text_length': 10000,
            'max_audio_duration': 300,  # 5 minutes
            'max_image_size': (2048, 2048)
        }
    
    def generate_training_data(self, n_samples: int = 10000) -> pd.DataFrame:
        """
        Generate comprehensive training data for all modalities
        """
        print(f"Generating {n_samples} training samples...")
        
        data = []
        
        for i in range(n_samples):
            # Generate transaction metadata
            transaction_id = f"TXN_{i:06d}"
            timestamp = datetime.now() - timedelta(days=random.randint(0, 365))
            amount = random.uniform(10, 50000)
            account_id = f"ACC_{random.randint(100000, 999999)}"
            
            # Determine if this is fraud (30% fraud rate)
            is_fraud = random.random() < 0.3
            
            # Generate text data
            if is_fraud:
                text_data = self._generate_fraud_text()
            else:
                text_data = self._generate_legitimate_text()
            
            # Generate audio features (synthetic)
            audio_features = self._generate_audio_features(is_fraud)
            
            # Generate image features (synthetic)
            image_features = self._generate_image_features(is_fraud)
            
            # Combine all data
            sample = {
                'transaction_id': transaction_id,
                'timestamp': timestamp,
                'amount': amount,
                'account_id': account_id,
                'text_data': text_data,
                'is_fraud': int(is_fraud),
                'fraud_type': self._get_fraud_type(is_fraud),
                'risk_score': random.uniform(0.1, 0.9) if is_fraud else random.uniform(0.1, 0.4),
                'location': f"{random.choice(['NY', 'CA', 'TX', 'FL', 'IL'])}_{random.randint(10000, 99999)}",
                'device_type': random.choice(['mobile', 'desktop', 'tablet']),
                'ip_address': f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
                'user_agent': random.choice([
                    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                    'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15'
                ])
            }
            
            # Add audio features
            sample.update(audio_features)
            
            # Add image features
            sample.update(image_features)
            
            data.append(sample)
        
        df = pd.DataFrame(data)
        
        # Save to CSV
        df.to_csv('data/master_log.csv', index=False)
        print(f"Training data saved to data/master_log.csv")
        
        return df
    
    def _generate_fraud_text(self) -> str:
        """Generate fraudulent text patterns"""
        fraud_templates = [
            "URGENT: Your account has been suspended. Click here to verify immediately or it will be closed.",
            "Congratulations! You've won $10,000! Click this link to claim your prize now.",
            "Your account needs immediate verification. Please update your personal information ASAP.",
            "Security alert: Unusual activity detected. Verify your identity by clicking here.",
            "Free money offer! No cost to you. Wire transfer required immediately.",
            "Your account will be frozen in 24 hours unless you verify your details now.",
            "Limited time offer: Get $5000 free. Click here before it expires.",
            "Urgent: Your payment failed. Update your account information immediately.",
            "You've been selected for a special offer. Claim your reward now.",
            "Account verification required. Click here to avoid suspension."
        ]
        return random.choice(fraud_templates)
    
    def _generate_legitimate_text(self) -> str:
        """Generate legitimate text patterns"""
        legitimate_templates = [
            "Thank you for your recent transaction. Your payment has been processed successfully.",
            "Your monthly statement is now available. Please review your account activity.",
            "Security alert: We've detected unusual activity on your account. Please contact us.",
            "Your balance inquiry shows $1,234.56 available funds.",
            "Transaction completed successfully. Reference number: TXN123456789.",
            "Your account statement for the month of December is ready for review.",
            "Payment received: $500.00 from John Doe. Thank you for using our services.",
            "Account update: Your contact information has been successfully updated.",
            "Your loan application has been approved. Congratulations!",
            "Customer service hours: Monday-Friday 9AM-5PM EST. Thank you for choosing us."
        ]
        return random.choice(legitimate_templates)
    
    def _generate_audio_features(self, is_fraud: bool) -> Dict[str, float]:
        """Generate synthetic audio features"""
        features = {}
        
        # Base features
        features['audio_duration'] = random.uniform(5, 120)
        features['audio_quality'] = random.uniform(0.6, 1.0)
        features['voice_clarity'] = random.uniform(0.5, 1.0)
        features['background_noise'] = random.uniform(0.0, 0.5)
        
        if is_fraud:
            # Fraud indicators
            features['stress_level'] = random.uniform(0.6, 1.0)
            features['speech_rate'] = random.uniform(150, 250)  # Words per minute
            features['pitch_variation'] = random.uniform(0.4, 1.0)
            features['pause_frequency'] = random.uniform(0.3, 1.0)
        else:
            # Legitimate indicators
            features['stress_level'] = random.uniform(0.0, 0.4)
            features['speech_rate'] = random.uniform(120, 180)
            features['pitch_variation'] = random.uniform(0.1, 0.3)
            features['pause_frequency'] = random.uniform(0.1, 0.3)
        
        return features
    
    def _generate_image_features(self, is_fraud: bool) -> Dict[str, float]:
        """Generate synthetic image features"""
        features = {}
        
        # Base features
        features['image_quality'] = random.uniform(0.5, 1.0)
        features['brightness'] = random.uniform(0.3, 0.8)
        features['contrast'] = random.uniform(0.2, 0.9)
        features['sharpness'] = random.uniform(0.4, 1.0)
        
        if is_fraud:
            # Fraud indicators
            features['blur_score'] = random.uniform(0.1, 0.6)
            features['noise_level'] = random.uniform(0.3, 1.0)
            features['tampering_score'] = random.uniform(0.4, 1.0)
            features['face_detection_confidence'] = random.uniform(0.2, 0.7)
        else:
            # Legitimate indicators
            features['blur_score'] = random.uniform(0.6, 1.0)
            features['noise_level'] = random.uniform(0.0, 0.3)
            features['tampering_score'] = random.uniform(0.0, 0.3)
            features['face_detection_confidence'] = random.uniform(0.7, 1.0)
        
        return features
    
    def _get_fraud_type(self, is_fraud: bool) -> str:
        """Get fraud type classification"""
        if not is_fraud:
            return "legitimate"
        
        fraud_types = [
            "phishing", "identity_theft", "account_takeover", 
            "synthetic_identity", "money_laundering", "card_fraud"
        ]
        return random.choice(fraud_types)
    
    def train_all_models(self, data: pd.DataFrame) -> Dict[str, Dict]:
        """
        Train all three models using the provided data
        """
        print("Training all VOXCRYPT models...")
        
        results = {}
        
        # Prepare text data for NLP training
        texts = data['text_data'].tolist()
        labels = data['is_fraud'].tolist()
        
        # Train NLP model
        print("\n=== Training NLP Model ===")
        nlp_results = self.nlp_processor.train(texts, labels)
        results['nlp'] = nlp_results
        
        # Prepare audio data for training
        audio_features = []
        for _, row in data.iterrows():
            features = {
                'audio_duration': row['audio_duration'],
                'audio_quality': row['audio_quality'],
                'voice_clarity': row['voice_clarity'],
                'background_noise': row['background_noise'],
                'stress_level': row['stress_level'],
                'speech_rate': row['speech_rate'],
                'pitch_variation': row['pitch_variation'],
                'pause_frequency': row['pause_frequency']
            }
            audio_features.append(features)
        
        # Train Audio model
        print("\n=== Training Audio Model ===")
        audio_results = self.audio_processor.train(audio_features, labels)
        results['audio'] = audio_results
        
        # Prepare image data for training
        image_features = []
        for _, row in data.iterrows():
            features = {
                'image_quality': row['image_quality'],
                'brightness': row['brightness'],
                'contrast': row['contrast'],
                'sharpness': row['sharpness'],
                'blur_score': row['blur_score'],
                'noise_level': row['noise_level'],
                'tampering_score': row['tampering_score'],
                'face_detection_confidence': row['face_detection_confidence']
            }
            image_features.append(features)
        
        # Train Vision model
        print("\n=== Training Vision Model ===")
        vision_results = self.vision_processor.train(image_features, labels)
        results['vision'] = vision_results
        
        # Mark as trained before saving
        self.is_trained = True
        
        # Save all models
        self.save_all_models()
        
        print("\n=== Training Complete ===")
        print(f"NLP Model Accuracy: {nlp_results['accuracy']:.4f}")
        print(f"Audio Model Accuracy: {audio_results['accuracy']:.4f}")
        print(f"Vision Model Accuracy: {vision_results['accuracy']:.4f}")
        
        return results
    
    def save_all_models(self):
        """Save all trained models"""
        if not self.is_trained:
            raise ValueError("Models must be trained before saving")
        
        self.nlp_processor.save_model(f"{self.models_path}/nlp_model.pkl")
        self.audio_processor.save_model(f"{self.models_path}/audio_model.pkl")
        self.vision_processor.save_model(f"{self.models_path}/vision_model.pkl")
        
        print("All models saved successfully")
    
    def load_all_models(self):
        """Load all trained models"""
        try:
            self.nlp_processor.load_model(f"{self.models_path}/nlp_model.pkl")
            self.audio_processor.load_model(f"{self.models_path}/audio_model.pkl")
            self.vision_processor.load_model(f"{self.models_path}/vision_model.pkl")
            
            self.is_trained = True
            print("All models loaded successfully")
        except Exception as e:
            print(f"Error loading models: {e}")
            self.is_trained = False
    
    def analyze_transaction(self, 
                          text_data: str = None,
                          audio_data: np.ndarray = None,
                          image_data: np.ndarray = None,
                          metadata: Dict = None) -> Dict[str, any]:
        """
        Analyze a transaction using all available modalities
        """
        if not self.is_trained:
            raise ValueError("Models must be trained before analysis")
        
        results = {
            'transaction_id': metadata.get('transaction_id', 'unknown'),
            'timestamp': datetime.now().isoformat(),
            'modalities_analyzed': [],
            'individual_results': {},
            'combined_analysis': {},
            'final_decision': 'UNKNOWN',
            'confidence': 0.0,
            'risk_level': 'UNKNOWN'
        }
        
        # Analyze text if provided
        if text_data:
            try:
                nlp_result = self.nlp_processor.predict(text_data)
                results['individual_results']['nlp'] = nlp_result
                results['modalities_analyzed'].append('text')
            except Exception as e:
                print(f"Error in NLP analysis: {e}")
                results['individual_results']['nlp'] = {'error': str(e)}
        
        # Analyze audio if provided
        if audio_data is not None and len(audio_data) > 0:
            try:
                audio_result = self.audio_processor.predict(audio_data)
                results['individual_results']['audio'] = audio_result
                results['modalities_analyzed'].append('audio')
            except Exception as e:
                print(f"Error in audio analysis: {e}")
                results['individual_results']['audio'] = {'error': str(e)}
        
        # Analyze image if provided
        if image_data is not None and len(image_data) > 0:
            try:
                vision_result = self.vision_processor.predict(image_data)
                results['individual_results']['vision'] = vision_result
                results['modalities_analyzed'].append('image')
            except Exception as e:
                print(f"Error in vision analysis: {e}")
                results['individual_results']['vision'] = {'error': str(e)}
        
        # Combine results
        results['combined_analysis'] = self._combine_modality_results(results['individual_results'])
        
        # Make final decision
        final_decision = self._make_final_decision(results['combined_analysis'])
        results['final_decision'] = final_decision['decision']
        results['confidence'] = final_decision['confidence']
        results['risk_level'] = final_decision['risk_level']
        
        return results
    
    def _combine_modality_results(self, individual_results: Dict) -> Dict:
        """Combine results from different modalities"""
        combined = {
            'fraud_probabilities': [],
            'risk_levels': [],
            'confidences': [],
            'fraud_indicators': [],
            'modality_count': 0
        }
        
        for modality, result in individual_results.items():
            if 'error' not in result:
                combined['fraud_probabilities'].append(result.get('fraud_probability', 0.0))
                combined['risk_levels'].append(result.get('risk_level', 'LOW'))
                combined['confidences'].append(result.get('confidence', 0.0))
                combined['fraud_indicators'].extend(result.get('fraud_indicators', []))
                combined['modality_count'] += 1
        
        # Calculate combined metrics
        if combined['fraud_probabilities']:
            combined['average_fraud_probability'] = np.mean(combined['fraud_probabilities'])
            combined['max_fraud_probability'] = np.max(combined['fraud_probabilities'])
            combined['min_fraud_probability'] = np.min(combined['fraud_probabilities'])
            combined['average_confidence'] = np.mean(combined['confidences'])
        else:
            combined['average_fraud_probability'] = 0.0
            combined['max_fraud_probability'] = 0.0
            combined['min_fraud_probability'] = 0.0
            combined['average_confidence'] = 0.0
        
        return combined
    
    def _make_final_decision(self, combined_analysis: Dict) -> Dict:
        """Make final fraud decision based on combined analysis"""
        avg_prob = combined_analysis['average_fraud_probability']
        max_prob = combined_analysis['max_fraud_probability']
        avg_confidence = combined_analysis['average_confidence']
        modality_count = combined_analysis['modality_count']
        
        # Weighted decision logic
        if modality_count == 0:
            return {
                'decision': 'UNKNOWN',
                'confidence': 0.0,
                'risk_level': 'UNKNOWN'
            }
        
        # High confidence threshold
        if avg_confidence < self.config['confidence_threshold']:
            return {
                'decision': 'INSUFFICIENT_DATA',
                'confidence': avg_confidence,
                'risk_level': 'UNKNOWN'
            }
        
        # Decision based on probabilities
        if max_prob > self.config['fraud_threshold']:
            decision = 'FRAUD'
            risk_level = 'HIGH'
        elif avg_prob > 0.5:
            decision = 'SUSPICIOUS'
            risk_level = 'MEDIUM'
        else:
            decision = 'LEGITIMATE'
            risk_level = 'LOW'
        
        # Adjust confidence based on modality count
        confidence_multiplier = min(1.0, modality_count / 3.0)  # Max at 3 modalities
        final_confidence = avg_confidence * confidence_multiplier
        
        return {
            'decision': decision,
            'confidence': final_confidence,
            'risk_level': risk_level
        }

# Flask API Application
app = Flask(__name__)
CORS(app)

# Initialize VOXCRYPT system
voxcrypt_system = VOXCRYPTSystem()

# HTML template for the web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>VOXCRYPT - Multimodal Fraud Detection</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        .container { max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #2c3e50; text-align: center; margin-bottom: 30px; }
        .section { margin: 30px 0; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }
        .form-group { margin: 15px 0; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
        input, textarea, select { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 4px; }
        button { background-color: #3498db; color: white; padding: 12px 24px; border: none; border-radius: 4px; cursor: pointer; font-size: 16px; }
        button:hover { background-color: #2980b9; }
        .result { margin-top: 20px; padding: 15px; border-radius: 5px; }
        .fraud { background-color: #ffebee; border-left: 4px solid #f44336; }
        .legitimate { background-color: #e8f5e8; border-left: 4px solid #4caf50; }
        .suspicious { background-color: #fff3e0; border-left: 4px solid #ff9800; }
        .unknown { background-color: #f3f3f3; border-left: 4px solid #9e9e9e; }
        .status { font-weight: bold; font-size: 18px; margin-bottom: 10px; }
        .details { margin-top: 10px; }
        .metric { display: inline-block; margin: 5px 10px 5px 0; padding: 5px 10px; background-color: #ecf0f1; border-radius: 3px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔒 VOXCRYPT - Multimodal Banking Fraud Detection</h1>
        
        <div class="section">
            <h2>System Status</h2>
            <p><strong>Status:</strong> <span id="system-status">Loading...</span></p>
            <p><strong>Models Trained:</strong> <span id="models-status">Checking...</span></p>
        </div>
        
        <div class="section">
            <h2>Fraud Detection Analysis</h2>
            <form id="analysis-form">
                <div class="form-group">
                    <label for="transaction-id">Transaction ID:</label>
                    <input type="text" id="transaction-id" name="transaction_id" placeholder="Enter transaction ID">
                </div>
                
                <div class="form-group">
                    <label for="text-data">Text Data (Optional):</label>
                    <textarea id="text-data" name="text_data" rows="4" placeholder="Enter text content to analyze..."></textarea>
                </div>
                
                <div class="form-group">
                    <label for="amount">Transaction Amount:</label>
                    <input type="number" id="amount" name="amount" placeholder="Enter amount">
                </div>
                
                <div class="form-group">
                    <label for="account-id">Account ID:</label>
                    <input type="text" id="account-id" name="account_id" placeholder="Enter account ID">
                </div>
                
                <button type="submit">Analyze Transaction</button>
            </form>
            
            <div id="analysis-result" class="result" style="display: none;">
                <div class="status" id="result-status"></div>
                <div class="details" id="result-details"></div>
            </div>
        </div>
        
        <div class="section">
            <h2>System Management</h2>
            <button onclick="trainModels()">Train Models</button>
            <button onclick="generateData()">Generate Sample Data</button>
            <button onclick="loadModels()">Load Models</button>
        </div>
    </div>
    
    <script>
        // Check system status on load
        window.onload = function() {
            checkStatus();
        };
        
        function checkStatus() {
            fetch('/api/status')
                .then(response => response.json())
                .then(data => {
                    document.getElementById('system-status').textContent = data.status;
                    document.getElementById('models-status').textContent = data.models_trained ? 'Yes' : 'No';
                })
                .catch(error => {
                    document.getElementById('system-status').textContent = 'Error';
                    console.error('Error:', error);
                });
        }
        
        document.getElementById('analysis-form').addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const data = Object.fromEntries(formData);
            
            fetch('/api/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            })
            .then(response => response.json())
            .then(result => {
                displayResult(result);
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Error analyzing transaction');
            });
        });
        
        function displayResult(result) {
            const resultDiv = document.getElementById('analysis-result');
            const statusDiv = document.getElementById('result-status');
            const detailsDiv = document.getElementById('result-details');
            
            resultDiv.style.display = 'block';
            
            // Set status and styling
            statusDiv.textContent = `Decision: ${result.final_decision}`;
            resultDiv.className = 'result ' + result.final_decision.toLowerCase();
            
            // Set details
            let details = `
                <div class="metric">Confidence: ${(result.confidence * 100).toFixed(1)}%</div>
                <div class="metric">Risk Level: ${result.risk_level}</div>
                <div class="metric">Modalities: ${result.modalities_analyzed.join(', ')}</div>
            `;
            
            if (result.combined_analysis) {
                details += `
                    <div class="metric">Avg Fraud Probability: ${(result.combined_analysis.average_fraud_probability * 100).toFixed(1)}%</div>
                    <div class="metric">Max Fraud Probability: ${(result.combined_analysis.max_fraud_probability * 100).toFixed(1)}%</div>
                `;
            }
            
            detailsDiv.innerHTML = details;
        }
        
        function trainModels() {
            fetch('/api/train', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    alert('Training completed! Check console for details.');
                    checkStatus();
                })
                .catch(error => {
                    console.error('Error:', error);
                    alert('Error training models');
                });
        }
        
        function generateData() {
            fetch('/api/generate-data', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    alert('Sample data generated successfully!');
                })
                .catch(error => {
                    console.error('Error:', error);
                    alert('Error generating data');
                });
        }
        
        function loadModels() {
            fetch('/api/load-models', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    alert('Models loaded successfully!');
                    checkStatus();
                })
                .catch(error => {
                    console.error('Error:', error);
                    alert('Error loading models');
                });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Serve the main web interface"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/status')
def api_status():
    """Get system status"""
    return jsonify({
        'status': 'RUNNING',
        'models_trained': voxcrypt_system.is_trained,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """Analyze transaction for fraud"""
    try:
        data = request.get_json()
        
        # Prepare metadata
        metadata = {
            'transaction_id': data.get('transaction_id', 'unknown'),
            'amount': data.get('amount', 0),
            'account_id': data.get('account_id', 'unknown')
        }
        
        # Analyze transaction
        result = voxcrypt_system.analyze_transaction(
            text_data=data.get('text_data'),
            metadata=metadata
        )
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/train', methods=['POST'])
def api_train():
    """Train all models"""
    try:
        # Generate training data
        print("Generating training data...")
        training_data = voxcrypt_system.generate_training_data(5000)
        
        # Train models
        print("Training models...")
        results = voxcrypt_system.train_all_models(training_data)
        
        return jsonify({
            'status': 'success',
            'message': 'Models trained successfully',
            'results': results
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-data', methods=['POST'])
def api_generate_data():
    """Generate sample data"""
    try:
        data = voxcrypt_system.generate_training_data(1000)
        
        return jsonify({
            'status': 'success',
            'message': f'Generated {len(data)} samples',
            'samples': len(data)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/load-models', methods=['POST'])
def api_load_models():
    """Load trained models"""
    try:
        voxcrypt_system.load_all_models()
        
        return jsonify({
            'status': 'success',
            'message': 'Models loaded successfully'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health')
def api_health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

# Main execution
if __name__ == "__main__":
    print("VOXCRYPT - Multimodal Banking Fraud Detection System")
    print("=" * 60)
    
    # Check if we should run training
    if len(sys.argv) > 1 and sys.argv[1] == '--train':
        print("Starting training process...")
        
        # Generate training data
        training_data = voxcrypt_system.generate_training_data(10000)
        
        # Train all models
        results = voxcrypt_system.train_all_models(training_data)
        
        print("\nTraining completed successfully!")
        print("You can now run the API server with: python main_app.py")
        
    else:
        print("Starting VOXCRYPT API server...")
        print("Access the web interface at: http://localhost:5000")
        print("API endpoints available at: http://localhost:5000/api/")
        
        # Try to load existing models
        try:
            voxcrypt_system.load_all_models()
        except:
            print("No existing models found. Run with --train to train models first.")
        
        # Start Flask server
        app.run(host='0.0.0.0', port=5000, debug=True)
