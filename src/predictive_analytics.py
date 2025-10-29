import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import json
from fraud_prediction_engine import VOXCRYPTFraudPredictionEngine
from threat_intelligence import VOXCRYPTThreatIntelligence
from data_manager import VOXCRYPTDataManager

class VOXCRYPTPredictiveAnalytics:
    """Advanced predictive analytics dashboard for fraud prediction"""
    
    def __init__(self):
        self.prediction_engine = VOXCRYPTFraudPredictionEngine()
        self.threat_intelligence = VOXCRYPTThreatIntelligence()
        self.data_manager = VOXCRYPTDataManager()
        
        # Initialize models
        self._initialize_models()
    
    def _initialize_models(self):
        """Initialize prediction models with existing data"""
        try:
            # Load existing analysis history
            analysis_history = self.data_manager.get_analysis_history(100)
            
            if len(analysis_history) >= 10:
                # Train prediction model
                training_result = self.prediction_engine.train_prediction_model(analysis_history)
                print(f"Prediction model training: {training_result['status']}")
            else:
                # Use default model with demo data for new users
                self._initialize_demo_model()
                
        except Exception as e:
            print(f"Error initializing models: {e}")
            self._initialize_demo_model()
    
    def _initialize_demo_model(self):
        """Initialize with demo model for new users"""
        try:
            # Generate demo analysis history for training
            demo_history = self._generate_demo_analysis_history()
            
            # Train with demo data
            training_result = self.prediction_engine.train_prediction_model(demo_history)
            print(f"Demo model training: {training_result['status']}")
            
        except Exception as e:
            print(f"Error initializing demo model: {e}")
    
    def _generate_demo_analysis_history(self) -> List[Dict]:
        """Generate demo analysis history for new users"""
        import random
        from datetime import datetime, timedelta
        
        demo_history = []
        base_time = datetime.now() - timedelta(days=30)
        
        # Generate 20 demo analyses with varied risk levels
        for i in range(20):
            # Vary risk scores to create realistic patterns
            if i < 5:
                risk_score = random.uniform(0.1, 0.3)  # Low risk
            elif i < 15:
                risk_score = random.uniform(0.3, 0.7)  # Medium risk
            else:
                risk_score = random.uniform(0.7, 0.9)  # High risk
            
            analysis = {
                'timestamp': (base_time + timedelta(days=i)).isoformat(),
                'risk_score': risk_score,
                'fraud_probability': risk_score,
                'analysis_type': random.choice(['text', 'multimodal', 'image']),
                'results': {
                    'text_analysis': {
                        'risk_score': risk_score,
                        'found_keywords': {'urgent': 0.2, 'verify': 0.1} if risk_score > 0.5 else {}
                    },
                    'audio_analysis': {
                        'voice_spoofing_score': random.uniform(0.1, 0.8),
                        'vocal_stress_score': random.uniform(0.1, 0.8)
                    },
                    'image_analysis': {
                        'deepfake_score': random.uniform(0.1, 0.8),
                        'forgery_indicator': random.uniform(0.1, 0.8)
                    }
                }
            }
            demo_history.append(analysis)
        
        return demo_history
    
    def get_predictive_dashboard(self) -> Dict[str, Any]:
        """Get comprehensive predictive analytics dashboard"""
        try:
            # Get analysis history
            analysis_history = self.data_manager.get_analysis_history(100)
            
            # Generate predictions
            predictions = self._generate_predictions(analysis_history)
            
            # Create visualizations
            visualizations = self._create_predictive_visualizations(analysis_history, predictions)
            
            # Generate insights
            insights = self._generate_predictive_insights(analysis_history, predictions)
            
            # Get threat intelligence
            threat_intel = self._get_threat_intelligence_summary()
            
            return {
                'status': 'success',
                'predictions': predictions,
                'visualizations': visualizations,
                'insights': insights,
                'threat_intelligence': threat_intel,
                'dashboard_timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e),
                'predictions': {},
                'visualizations': {},
                'insights': {},
                'threat_intelligence': {}
            }
    
    def _generate_predictions(self, analysis_history: List[Dict]) -> Dict[str, Any]:
        """Generate fraud predictions"""
        predictions = {}
        
        # Current risk prediction
        current_prediction = self.prediction_engine.predict_fraud_risk(analysis_history)
        predictions['current_risk'] = current_prediction
        
        # Historical predictions
        if len(analysis_history) >= 10:
            historical_predictions = []
            for i in range(10, len(analysis_history)):
                context = analysis_history[i-10:i]
                pred = self.prediction_engine.predict_fraud_risk(context)
                historical_predictions.append({
                    'timestamp': analysis_history[i].get('timestamp', ''),
                    'predicted_risk': pred.get('risk_score', 0.0),
                    'actual_risk': analysis_history[i].get('risk_score', 0.0)
                })
            
            predictions['historical'] = historical_predictions
        
        # Future risk projection
        future_projection = self._project_future_risk(analysis_history)
        predictions['future_projection'] = future_projection
        
        return predictions
    
    def _project_future_risk(self, analysis_history: List[Dict]) -> Dict[str, Any]:
        """Project future fraud risk based on trends"""
        if len(analysis_history) < 5:
            return {'projection': 'insufficient_data', 'trend': 'stable'}
        
        # Extract recent risk scores
        recent_scores = [a.get('risk_score', 0.0) for a in analysis_history[-10:]]
        
        # Calculate trend
        x = np.arange(len(recent_scores))
        y = np.array(recent_scores)
        
        if len(y) > 1:
            slope = np.polyfit(x, y, 1)[0]
            trend = 'increasing' if slope > 0.01 else 'decreasing' if slope < -0.01 else 'stable'
        else:
            trend = 'stable'
        
        # Project next 7 days
        if trend == 'increasing':
            projected_risk = min(recent_scores[-1] + 0.1, 1.0)
        elif trend == 'decreasing':
            projected_risk = max(recent_scores[-1] - 0.1, 0.0)
        else:
            projected_risk = recent_scores[-1]
        
        return {
            'trend': trend,
            'projected_risk_7_days': projected_risk,
            'confidence': 0.7 if len(recent_scores) > 5 else 0.4,
            'trend_strength': abs(slope) if 'slope' in locals() else 0.0
        }
    
    def _create_predictive_visualizations(self, analysis_history: List[Dict], predictions: Dict) -> Dict[str, Any]:
        """Create predictive analytics visualizations"""
        visualizations = {}
        
        # Risk trend over time
        if analysis_history:
            timestamps = [datetime.fromisoformat(a.get('timestamp', datetime.now().isoformat())) 
                         for a in analysis_history[-20:]]
            risk_scores = [a.get('risk_score', 0.0) for a in analysis_history[-20:]]
            
            fig_trend = go.Figure()
            fig_trend.add_trace(go.Scatter(
                x=timestamps,
                y=risk_scores,
                mode='lines+markers',
                name='Actual Risk',
                line=dict(color='blue', width=2)
            ))
            
            # Add prediction line if available
            if 'future_projection' in predictions:
                future_dates = [timestamps[-1] + timedelta(days=i) for i in range(1, 8)]
                future_risk = [predictions['future_projection']['projected_risk_7_days']] * 7
                
                fig_trend.add_trace(go.Scatter(
                    x=future_dates,
                    y=future_risk,
                    mode='lines',
                    name='Projected Risk',
                    line=dict(color='red', width=2, dash='dash')
                ))
            
            fig_trend.update_layout(
                title='Fraud Risk Trend & Prediction',
                xaxis_title='Date',
                yaxis_title='Risk Score',
                height=400
            )
            
            visualizations['risk_trend'] = fig_trend
        
        # Risk distribution
        if analysis_history:
            risk_scores = [a.get('risk_score', 0.0) for a in analysis_history]
            
            fig_dist = go.Figure()
            fig_dist.add_trace(go.Histogram(
                x=risk_scores,
                nbinsx=20,
                name='Risk Distribution',
                marker_color='lightblue'
            ))
            
            fig_dist.update_layout(
                title='Risk Score Distribution',
                xaxis_title='Risk Score',
                yaxis_title='Frequency',
                height=300
            )
            
            visualizations['risk_distribution'] = fig_dist
        
        # Prediction accuracy (if historical predictions available)
        if 'historical' in predictions and predictions['historical']:
            hist_preds = predictions['historical']
            predicted_risks = [p['predicted_risk'] for p in hist_preds]
            actual_risks = [p['actual_risk'] for p in hist_preds]
            
            fig_accuracy = go.Figure()
            fig_accuracy.add_trace(go.Scatter(
                x=predicted_risks,
                y=actual_risks,
                mode='markers',
                name='Predictions vs Actual',
                marker=dict(size=8, color='green')
            ))
            
            # Add perfect prediction line
            fig_accuracy.add_trace(go.Scatter(
                x=[0, 1],
                y=[0, 1],
                mode='lines',
                name='Perfect Prediction',
                line=dict(color='red', dash='dash')
            ))
            
            fig_accuracy.update_layout(
                title='Prediction Accuracy',
                xaxis_title='Predicted Risk',
                yaxis_title='Actual Risk',
                height=400
            )
            
            visualizations['prediction_accuracy'] = fig_accuracy
        
        # Threat intelligence heatmap
        threat_heatmap = self._create_threat_heatmap()
        visualizations['threat_heatmap'] = threat_heatmap
        
        return visualizations
    
    def _create_threat_heatmap(self) -> go.Figure:
        """Create threat intelligence heatmap"""
        # Sample threat data (in real system, this would come from threat feeds)
        threat_categories = ['Phishing', 'Voice Spoofing', 'Deepfake', 'Social Engineering', 'Financial Fraud']
        time_periods = ['Last 24h', 'Last 7d', 'Last 30d', 'Last 90d']
        
        # Generate sample threat levels
        threat_data = np.random.randint(0, 10, (len(threat_categories), len(time_periods)))
        
        fig = go.Figure(data=go.Heatmap(
            z=threat_data,
            x=time_periods,
            y=threat_categories,
            colorscale='Reds',
            showscale=True
        ))
        
        fig.update_layout(
            title='Threat Intelligence Heatmap',
            height=400
        )
        
        return fig
    
    def _generate_predictive_insights(self, analysis_history: List[Dict], predictions: Dict) -> Dict[str, Any]:
        """Generate predictive insights and recommendations"""
        insights = {}
        
        # Current risk analysis
        current_risk = predictions.get('current_risk', {})
        insights['current_risk_level'] = current_risk.get('risk_level', 'unknown')
        insights['current_risk_score'] = current_risk.get('risk_score', 0.0)
        insights['current_confidence'] = current_risk.get('confidence', 0.0)
        
        # Risk factors
        insights['top_risk_factors'] = current_risk.get('risk_factors', [])
        insights['recommendations'] = current_risk.get('recommendations', [])
        
        # Trend analysis
        if 'future_projection' in predictions:
            future = predictions['future_projection']
            insights['trend_direction'] = future.get('trend', 'stable')
            insights['trend_confidence'] = future.get('confidence', 0.0)
            insights['projected_risk'] = future.get('projected_risk_7_days', 0.0)
        
        # Historical patterns
        if analysis_history:
            risk_scores = [a.get('risk_score', 0.0) for a in analysis_history]
            insights['avg_risk_score'] = np.mean(risk_scores)
            insights['max_risk_score'] = np.max(risk_scores)
            insights['risk_volatility'] = np.std(risk_scores)
            
            # High-risk periods
            high_risk_periods = [i for i, score in enumerate(risk_scores) if score > 0.7]
            insights['high_risk_frequency'] = len(high_risk_periods) / len(risk_scores) if risk_scores else 0
        
        # Prediction model insights
        if self.prediction_engine.is_trained:
            model_insights = self.prediction_engine.get_prediction_insights()
            insights['model_insights'] = model_insights.get('insights', {})
        
        # Threat intelligence insights
        threat_summary = self.threat_intelligence.get_threat_summary()
        insights['threat_landscape'] = threat_summary
        
        return insights
    
    def _get_threat_intelligence_summary(self) -> Dict[str, Any]:
        """Get threat intelligence summary"""
        return {
            'active_threats': self._get_active_threats(),
            'threat_trends': self._get_threat_trends(),
            'recommended_actions': self._get_recommended_actions()
        }
    
    def _get_active_threats(self) -> List[Dict[str, Any]]:
        """Get currently active threats"""
        return [
            {
                'threat_type': 'Phishing',
                'severity': 'High',
                'description': 'Increased phishing attempts targeting financial information',
                'affected_systems': ['Email', 'SMS', 'Social Media'],
                'last_seen': datetime.now().isoformat()
            },
            {
                'threat_type': 'Voice Spoofing',
                'severity': 'Medium',
                'description': 'AI-generated voice calls impersonating bank officials',
                'affected_systems': ['Phone', 'VoIP'],
                'last_seen': (datetime.now() - timedelta(hours=2)).isoformat()
            },
            {
                'threat_type': 'Deepfake',
                'severity': 'High',
                'description': 'Synthetic video content used for identity verification bypass',
                'affected_systems': ['Video Calls', 'ID Verification'],
                'last_seen': (datetime.now() - timedelta(days=1)).isoformat()
            }
        ]
    
    def _get_threat_trends(self) -> Dict[str, Any]:
        """Get threat trend analysis"""
        return {
            'phishing_trend': 'increasing',
            'voice_spoofing_trend': 'stable',
            'deepfake_trend': 'increasing',
            'overall_threat_level': 'high',
            'trend_period': 'last_30_days'
        }
    
    def _get_recommended_actions(self) -> List[str]:
        """Get recommended security actions"""
        return [
            "Enable multi-factor authentication on all accounts",
            "Implement voice verification for high-value transactions",
            "Deploy deepfake detection for video calls",
            "Conduct security awareness training for users",
            "Update threat detection rules based on current patterns",
            "Implement real-time fraud monitoring",
            "Establish incident response procedures"
        ]
    
    def get_user_risk_profile(self, user_id: str = None) -> Dict[str, Any]:
        """Get personalized risk profile for user"""
        # This would typically be based on user-specific data
        # For now, we'll generate a sample profile
        
        profile = {
            'user_id': user_id or 'anonymous',
            'risk_level': 'medium',
            'risk_score': 0.45,
            'vulnerability_factors': [
                'Frequent online transactions',
                'High-value account activity',
                'Multiple communication channels'
            ],
            'protective_factors': [
                'Two-factor authentication enabled',
                'Regular security updates',
                'Awareness of common scams'
            ],
            'recommended_actions': [
                'Enable transaction alerts',
                'Use official communication channels only',
                'Verify unusual requests through multiple channels'
            ],
            'last_updated': datetime.now().isoformat()
        }
        
        return profile
    
    def generate_fraud_alert(self, analysis_data: Dict) -> Dict[str, Any]:
        """Generate real-time fraud alert based on prediction"""
        # Analyze current interaction for threats
        text = analysis_data.get('text', '')
        threat_analysis = self.threat_intelligence.analyze_text_threats(text)
        
        # Get prediction
        analysis_history = self.data_manager.get_analysis_history(20)
        prediction = self.prediction_engine.predict_fraud_risk(analysis_history, analysis_data)
        
        # Generate alert
        alert_level = 'low'
        if prediction.get('risk_score', 0) > 0.8 or threat_analysis.get('threat_score', 0) > 0.8:
            alert_level = 'critical'
        elif prediction.get('risk_score', 0) > 0.6 or threat_analysis.get('threat_score', 0) > 0.6:
            alert_level = 'high'
        elif prediction.get('risk_score', 0) > 0.4 or threat_analysis.get('threat_score', 0) > 0.4:
            alert_level = 'medium'
        
        alert = {
            'alert_id': f"ALERT_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            'timestamp': datetime.now().isoformat(),
            'alert_level': alert_level,
            'predicted_risk': prediction.get('risk_score', 0.0),
            'threat_score': threat_analysis.get('threat_score', 0.0),
            'threats_detected': threat_analysis.get('threats', []),
            'risk_factors': prediction.get('risk_factors', []),
            'recommendations': prediction.get('recommendations', []),
            'immediate_actions': self._get_immediate_actions(alert_level),
            'requires_attention': alert_level in ['high', 'critical']
        }
        
        return alert
    
    def _get_immediate_actions(self, alert_level: str) -> List[str]:
        """Get immediate actions based on alert level"""
        if alert_level == 'critical':
            return [
                "🚨 STOP all financial transactions immediately",
                "🔒 Change all passwords and enable 2FA",
                "📞 Contact your bank directly",
                "🚫 Do not respond to any requests"
            ]
        elif alert_level == 'high':
            return [
                "⚠️ Verify all requests through official channels",
                "🔍 Check account statements for unauthorized activity",
                "📱 Enable transaction alerts",
                "🛡️ Update security settings"
            ]
        elif alert_level == 'medium':
            return [
                "👀 Stay alert for suspicious activity",
                "✅ Verify sender identity",
                "🔐 Keep security software updated"
            ]
        else:
            return [
                "✅ Continue normal precautions",
                "📊 Monitor for changes in risk patterns"
            ]
