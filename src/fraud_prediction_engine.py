import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import json
import pickle
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import warnings
warnings.filterwarnings('ignore')

class VOXCRYPTFraudPredictionEngine:
    """AI-Powered Fraud Prediction Engine - Predicts fraud BEFORE it happens"""
    
    def __init__(self):
        self.prediction_model = None
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_importance = {}
        self.prediction_history = []
        
        # Behavioral patterns for prediction
        self.behavioral_patterns = {
            'communication_frequency': [],
            'risk_score_trends': [],
            'fraud_type_patterns': [],
            'time_patterns': [],
            'user_interactions': []
        }
    
    def extract_behavioral_features(self, analysis_history: List[Dict]) -> Dict[str, float]:
        """Extract behavioral features from analysis history"""
        if not analysis_history:
            return self._get_default_features()
        
        features = {}
        
        # Communication frequency analysis
        recent_analyses = [a for a in analysis_history if 
                          (datetime.now() - datetime.fromisoformat(a.get('timestamp', datetime.now().isoformat()))).days <= 7]
        
        features['analyses_last_7_days'] = len(recent_analyses)
        features['analyses_last_30_days'] = len([a for a in analysis_history if 
                                                (datetime.now() - datetime.fromisoformat(a.get('timestamp', datetime.now().isoformat()))).days <= 30])
        
        # Risk score trends
        risk_scores = [a.get('risk_score', 0) for a in analysis_history if a.get('risk_score') is not None]
        if risk_scores:
            features['avg_risk_score'] = np.mean(risk_scores)
            features['max_risk_score'] = np.max(risk_scores)
            features['risk_score_std'] = np.std(risk_scores)
            features['risk_score_trend'] = self._calculate_trend(risk_scores[-10:]) if len(risk_scores) >= 10 else 0
        else:
            features.update(self._get_default_risk_features())
        
        # Fraud type patterns
        fraud_types = [a.get('results', {}).get('final_analysis', {}).get('fraud_type', 'unknown') 
                      for a in analysis_history]
        fraud_type_counts = {ft: fraud_types.count(ft) for ft in set(fraud_types)}
        
        features['phishing_attempts'] = fraud_type_counts.get('phishing', 0)
        features['voice_spoofing_attempts'] = fraud_type_counts.get('voice_spoofing', 0)
        features['deepfake_attempts'] = fraud_type_counts.get('deepfake', 0)
        features['total_fraud_attempts'] = sum(fraud_type_counts.values())
        
        # Time pattern analysis
        timestamps = [datetime.fromisoformat(a.get('timestamp', datetime.now().isoformat())) 
                     for a in analysis_history]
        if timestamps:
            hours = [t.hour for t in timestamps]
            features['avg_hour_of_day'] = np.mean(hours)
            features['night_activity'] = sum(1 for h in hours if h < 6 or h > 22)
            features['weekend_activity'] = sum(1 for t in timestamps if t.weekday() >= 5)
        
        # Analysis type patterns
        analysis_types = [a.get('analysis_type', 'unknown') for a in analysis_history]
        features['multimodal_analyses'] = analysis_types.count('multimodal')
        features['text_only_analyses'] = analysis_types.count('text')
        features['audio_only_analyses'] = analysis_types.count('audio')
        features['image_only_analyses'] = analysis_types.count('image')
        
        # Recent activity indicators
        features['recent_high_risk'] = sum(1 for a in recent_analyses if a.get('risk_score', 0) > 0.7)
        features['consecutive_high_risk'] = self._count_consecutive_high_risk(analysis_history)
        
        return features
    
    def _get_default_features(self) -> Dict[str, float]:
        """Get default features for new users"""
        return {
            'analyses_last_7_days': 0,
            'analyses_last_30_days': 0,
            'avg_risk_score': 0.0,
            'max_risk_score': 0.0,
            'risk_score_std': 0.0,
            'risk_score_trend': 0.0,
            'phishing_attempts': 0,
            'voice_spoofing_attempts': 0,
            'deepfake_attempts': 0,
            'total_fraud_attempts': 0,
            'avg_hour_of_day': 12.0,
            'night_activity': 0,
            'weekend_activity': 0,
            'multimodal_analyses': 0,
            'text_only_analyses': 0,
            'audio_only_analyses': 0,
            'image_only_analyses': 0,
            'recent_high_risk': 0,
            'consecutive_high_risk': 0
        }
    
    def _get_default_risk_features(self) -> Dict[str, float]:
        """Get default risk features"""
        return {
            'avg_risk_score': 0.0,
            'max_risk_score': 0.0,
            'risk_score_std': 0.0,
            'risk_score_trend': 0.0
        }
    
    def _calculate_trend(self, values: List[float]) -> float:
        """Calculate trend direction (-1 to 1)"""
        if len(values) < 2:
            return 0.0
        
        x = np.arange(len(values))
        y = np.array(values)
        
        # Simple linear regression slope
        slope = np.polyfit(x, y, 1)[0]
        
        # Normalize to -1 to 1 range
        return np.clip(slope / np.std(y) if np.std(y) > 0 else 0, -1, 1)
    
    def _count_consecutive_high_risk(self, analysis_history: List[Dict]) -> int:
        """Count consecutive high-risk analyses"""
        consecutive = 0
        max_consecutive = 0
        
        for analysis in reversed(analysis_history):
            if analysis.get('risk_score', 0) > 0.7:
                consecutive += 1
                max_consecutive = max(max_consecutive, consecutive)
            else:
                break
        
        return max_consecutive
    
    def train_prediction_model(self, analysis_history: List[Dict]) -> Dict[str, Any]:
        """Train the fraud prediction model"""
        if len(analysis_history) < 10:
            return {"status": "insufficient_data", "message": "Need at least 10 analyses to train model"}
        
        # Prepare training data
        X = []
        y = []
        
        for i in range(10, len(analysis_history)):
            # Use previous 10 analyses as context
            context = analysis_history[i-10:i]
            current_analysis = analysis_history[i]
            
            # Extract features from context
            features = self.extract_behavioral_features(context)
            X.append(list(features.values()))
            
            # Target: whether current analysis was high risk
            target = 1 if current_analysis.get('risk_score', 0) > 0.7 else 0
            y.append(target)
        
        X = np.array(X)
        y = np.array(y)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train ensemble model
        self.prediction_model = GradientBoostingClassifier(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=6,
            random_state=42
        )
        
        self.prediction_model.fit(X_train_scaled, y_train)
        
        # Evaluate model
        y_pred = self.prediction_model.predict(X_test_scaled)
        
        metrics = {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, zero_division=0),
            'recall': recall_score(y_test, y_pred, zero_division=0),
            'f1_score': f1_score(y_test, y_pred, zero_division=0)
        }
        
        # Feature importance
        feature_names = list(self._get_default_features().keys())
        self.feature_importance = dict(zip(feature_names, self.prediction_model.feature_importances_))
        
        self.is_trained = True
        
        return {
            "status": "success",
            "metrics": metrics,
            "feature_importance": self.feature_importance,
            "training_samples": len(X_train),
            "test_samples": len(X_test)
        }
    
    def predict_fraud_risk(self, analysis_history: List[Dict], current_context: Dict = None) -> Dict[str, Any]:
        """Predict fraud risk for upcoming interaction"""
        if not self.is_trained:
            # Provide intelligent default predictions for new users
            return self._get_default_prediction(analysis_history, current_context)
        
        # Extract features from recent history
        recent_history = analysis_history[-10:] if len(analysis_history) >= 10 else analysis_history
        features = self.extract_behavioral_features(recent_history)
        
        # Add current context features if provided
        if current_context:
            features.update(self._extract_context_features(current_context))
        
        # Ensure feature vector matches expected dimensions
        expected_features = list(self._get_default_features().keys())
        if current_context:
            expected_features.extend(['current_hour', 'is_night_time', 'is_weekend', 
                                    'has_urgent_keywords', 'is_unknown_sender', 'unusual_location'])
        
        # Align features with expected order
        feature_vector = np.array([features.get(f, 0.0) for f in expected_features]).reshape(1, -1)
        
        # Use safe scaling - handle dimension mismatch
        try:
            feature_vector_scaled = self.scaler.transform(feature_vector)
        except ValueError as e:
            if "features" in str(e):
                # Retrain scaler with correct dimensions
                print(f"Retraining scaler due to feature mismatch: {e}")
                self._retrain_scaler_with_context(analysis_history, current_context is not None)
                feature_vector_scaled = self.scaler.transform(feature_vector)
            else:
                raise e
        
        # Make prediction
        risk_probability = self.prediction_model.predict_proba(feature_vector_scaled)[0][1]
        risk_class = self.prediction_model.predict(feature_vector_scaled)[0]
        
        # Calculate confidence based on feature consistency
        confidence = self._calculate_prediction_confidence(features, analysis_history)
        
        # Generate risk factors
        risk_factors = self._identify_risk_factors(features)
        
        # Generate recommendations
        recommendations = self._generate_prediction_recommendations(risk_probability, risk_factors)
        
        # Store prediction
        prediction = {
            'timestamp': datetime.now().isoformat(),
            'risk_probability': float(risk_probability),
            'risk_class': int(risk_class),
            'confidence': float(confidence),
            'risk_factors': risk_factors,
            'recommendations': recommendations,
            'features_used': features
        }
        
        self.prediction_history.append(prediction)
        
        return {
            "status": "success",
            "risk_score": float(risk_probability),
            "risk_level": self._classify_risk_level(risk_probability),
            "confidence": float(confidence),
            "risk_factors": risk_factors,
            "recommendations": recommendations,
            "prediction_id": f"PRED_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        }
    
    def _get_default_prediction(self, analysis_history: List[Dict], current_context: Dict = None) -> Dict[str, Any]:
        """Get intelligent default prediction for new users"""
        # Base risk score
        base_risk = 0.3  # Moderate risk for new users
        
        # Adjust based on recent history
        if analysis_history:
            recent_risks = [a.get('risk_score', 0.0) for a in analysis_history[-5:]]
            if recent_risks:
                avg_recent_risk = np.mean(recent_risks)
                base_risk = max(0.1, min(0.8, avg_recent_risk + 0.1))
        
        # Adjust based on current context
        if current_context:
            text = current_context.get('text', '').lower()
            if any(keyword in text for keyword in ['urgent', 'immediate', 'verify', 'suspended']):
                base_risk += 0.2
            if any(keyword in text for keyword in ['debit', 'credit', 'cvv', 'ssn']):
                base_risk += 0.3
        
        # Generate risk factors
        risk_factors = []
        if base_risk > 0.5:
            risk_factors.append("New user with limited history")
        if current_context and 'urgent' in current_context.get('text', '').lower():
            risk_factors.append("Urgent language detected")
        
        # Generate recommendations
        recommendations = [
            "✅ Continue normal precautions",
            "📊 System learning from your interactions",
            "🔍 Verify unusual requests through official channels"
        ]
        
        if base_risk > 0.6:
            recommendations.extend([
                "⚠️ Be extra cautious with financial requests",
                "🛡️ Enable two-factor authentication"
            ])
        
        return {
            "status": "success",
            "risk_score": min(base_risk, 1.0),
            "risk_level": self._classify_risk_level(base_risk),
            "confidence": 0.6,  # Moderate confidence for new users
            "risk_factors": risk_factors,
            "recommendations": recommendations,
            "prediction_id": f"PRED_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "note": "Using intelligent defaults - system learning from your interactions"
        }
    
    def _extract_context_features(self, context: Dict) -> Dict[str, float]:
        """Extract features from current context"""
        features = {}
        
        # Time-based features
        current_hour = datetime.now().hour
        features['current_hour'] = current_hour
        features['is_night_time'] = 1 if current_hour < 6 or current_hour > 22 else 0
        features['is_weekend'] = 1 if datetime.now().weekday() >= 5 else 0
        
        # Context-specific features
        features['has_urgent_keywords'] = 1 if context.get('has_urgent_keywords', False) else 0
        features['is_unknown_sender'] = 1 if context.get('is_unknown_sender', False) else 0
        features['unusual_location'] = 1 if context.get('unusual_location', False) else 0
        
        return features
    
    def _retrain_scaler_with_context(self, analysis_history: List[Dict], include_context: bool = False):
        """Retrain scaler with correct feature dimensions"""
        try:
            # Generate training data with correct feature dimensions
            training_data = []
            for analysis in analysis_history:
                features = self.extract_behavioral_features([analysis])
                if include_context:
                    # Add default context features
                    context_features = {
                        'current_hour': 12.0,
                        'is_night_time': 0,
                        'is_weekend': 0,
                        'has_urgent_keywords': 0,
                        'is_unknown_sender': 0,
                        'unusual_location': 0
                    }
                    features.update(context_features)
                
                training_data.append(list(features.values()))
            
            if training_data:
                # Retrain scaler
                X = np.array(training_data)
                self.scaler.fit(X)
                print(f"Scaler retrained with {X.shape[1]} features")
            else:
                # Use default features for retraining
                default_features = self._get_default_features()
                if include_context:
                    default_features.update({
                        'current_hour': 12.0,
                        'is_night_time': 0,
                        'is_weekend': 0,
                        'has_urgent_keywords': 0,
                        'is_unknown_sender': 0,
                        'unusual_location': 0
                    })
                
                X = np.array([list(default_features.values())])
                self.scaler.fit(X)
                print(f"Scaler retrained with default features: {X.shape[1]} features")
                
        except Exception as e:
            print(f"Error retraining scaler: {e}")
            # Fallback to default scaler
            self.scaler = StandardScaler()
    
    def _calculate_prediction_confidence(self, features: Dict, history: List[Dict]) -> float:
        """Calculate confidence in prediction based on data quality"""
        confidence = 0.5  # Base confidence
        
        # More history = higher confidence
        if len(history) > 20:
            confidence += 0.2
        elif len(history) > 10:
            confidence += 0.1
        
        # Consistent patterns = higher confidence
        if features.get('risk_score_std', 1) < 0.2:
            confidence += 0.1
        
        # Recent activity = higher confidence
        if features.get('analyses_last_7_days', 0) > 0:
            confidence += 0.1
        
        return min(confidence, 1.0)
    
    def _identify_risk_factors(self, features: Dict) -> List[str]:
        """Identify key risk factors"""
        risk_factors = []
        
        if features.get('consecutive_high_risk', 0) > 2:
            risk_factors.append("Multiple consecutive high-risk analyses")
        
        if features.get('recent_high_risk', 0) > 3:
            risk_factors.append("Frequent recent high-risk interactions")
        
        if features.get('risk_score_trend', 0) > 0.3:
            risk_factors.append("Increasing risk trend")
        
        if features.get('night_activity', 0) > 2:
            risk_factors.append("Unusual night-time activity")
        
        if features.get('total_fraud_attempts', 0) > 5:
            risk_factors.append("History of multiple fraud attempts")
        
        if features.get('phishing_attempts', 0) > 2:
            risk_factors.append("Frequent phishing attempts")
        
        return risk_factors
    
    def _generate_prediction_recommendations(self, risk_score: float, risk_factors: List[str]) -> List[str]:
        """Generate recommendations based on prediction"""
        recommendations = []
        
        if risk_score > 0.8:
            recommendations.extend([
                "🚨 HIGH RISK: Avoid any financial transactions",
                "Verify all communications through official channels",
                "Enable two-factor authentication on all accounts",
                "Monitor bank statements closely"
            ])
        elif risk_score > 0.6:
            recommendations.extend([
                "⚠️ MEDIUM-HIGH RISK: Be extra cautious",
                "Double-check sender identity before responding",
                "Avoid clicking suspicious links",
                "Use official contact methods to verify requests"
            ])
        elif risk_score > 0.4:
            recommendations.extend([
                "⚡ MODERATE RISK: Stay alert",
                "Verify unusual requests",
                "Keep security software updated"
            ])
        else:
            recommendations.extend([
                "✅ LOW RISK: Normal precautions",
                "Continue monitoring for changes"
            ])
        
        # Add specific recommendations based on risk factors
        if "Multiple consecutive high-risk analyses" in risk_factors:
            recommendations.append("Consider changing communication patterns")
        
        if "Unusual night-time activity" in risk_factors:
            recommendations.append("Avoid late-night financial activities")
        
        return recommendations
    
    def _classify_risk_level(self, risk_score: float) -> str:
        """Classify risk level based on score"""
        if risk_score > 0.8:
            return "CRITICAL"
        elif risk_score > 0.6:
            return "HIGH"
        elif risk_score > 0.4:
            return "MEDIUM"
        else:
            return "LOW"
    
    def get_prediction_insights(self) -> Dict[str, Any]:
        """Get insights from prediction history"""
        if not self.prediction_history:
            return {"status": "no_predictions", "insights": {}}
        
        recent_predictions = self.prediction_history[-20:]  # Last 20 predictions
        
        avg_risk = np.mean([p['risk_probability'] for p in recent_predictions])
        high_risk_predictions = [p for p in recent_predictions if p['risk_probability'] > 0.7]
        
        insights = {
            'total_predictions': len(self.prediction_history),
            'recent_avg_risk': float(avg_risk),
            'high_risk_predictions': len(high_risk_predictions),
            'prediction_accuracy': self._calculate_prediction_accuracy(),
            'top_risk_factors': self._get_top_risk_factors(),
            'risk_trend': self._calculate_risk_trend()
        }
        
        return {"status": "success", "insights": insights}
    
    def _calculate_prediction_accuracy(self) -> float:
        """Calculate prediction accuracy (simplified)"""
        if len(self.prediction_history) < 5:
            return 0.0
        
        # This is a simplified accuracy calculation
        # In a real system, you'd compare predictions with actual outcomes
        recent_predictions = self.prediction_history[-10:]
        avg_confidence = np.mean([p['confidence'] for p in recent_predictions])
        return float(avg_confidence)
    
    def _get_top_risk_factors(self) -> List[str]:
        """Get most common risk factors"""
        all_factors = []
        for prediction in self.prediction_history[-20:]:
            all_factors.extend(prediction.get('risk_factors', []))
        
        factor_counts = {}
        for factor in all_factors:
            factor_counts[factor] = factor_counts.get(factor, 0) + 1
        
        return sorted(factor_counts.items(), key=lambda x: x[1], reverse=True)[:5]
    
    def _calculate_risk_trend(self) -> str:
        """Calculate overall risk trend"""
        if len(self.prediction_history) < 5:
            return "insufficient_data"
        
        recent_scores = [p['risk_probability'] for p in self.prediction_history[-10:]]
        trend = self._calculate_trend(recent_scores)
        
        if trend > 0.1:
            return "increasing"
        elif trend < -0.1:
            return "decreasing"
        else:
            return "stable"
    
    def save_model(self, filepath: str):
        """Save trained model to file"""
        if self.is_trained:
            model_data = {
                'model': self.prediction_model,
                'scaler': self.scaler,
                'feature_importance': self.feature_importance,
                'is_trained': self.is_trained
            }
            with open(filepath, 'wb') as f:
                pickle.dump(model_data, f)
    
    def load_model(self, filepath: str):
        """Load trained model from file"""
        try:
            with open(filepath, 'rb') as f:
                model_data = pickle.load(f)
            
            self.prediction_model = model_data['model']
            self.scaler = model_data['scaler']
            self.feature_importance = model_data['feature_importance']
            self.is_trained = model_data['is_trained']
            
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
