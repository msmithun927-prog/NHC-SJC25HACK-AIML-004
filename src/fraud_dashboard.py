"""
VOXCRYPT Fraud Detection Dashboard
Interactive dashboard for fraud analysts with real-time alerts and multimodal evidence
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
from typing import Dict, List, Any, Optional
import numpy as np

class VOXCRYPTFraudDashboard:
    """Interactive fraud detection dashboard for analysts"""
    
    def __init__(self):
        self.alert_categories = {
            'HIGH_RISK_TRANSACTION': {'color': 'red', 'icon': '🚨', 'priority': 1},
            'SUSPICIOUS_PATTERN': {'color': 'orange', 'icon': '⚠️', 'priority': 2},
            'BIOMETRIC_MISMATCH': {'color': 'purple', 'icon': '🔍', 'priority': 3},
            'GEOGRAPHIC_ANOMALY': {'color': 'blue', 'icon': '🌍', 'priority': 4},
            'TEMPORAL_ANOMALY': {'color': 'yellow', 'icon': '⏰', 'priority': 5}
        }
        
        self.risk_levels = {
            'CRITICAL': {'score': 90, 'color': '#FF0000', 'action': 'Immediate Block'},
            'HIGH': {'score': 70, 'color': '#FF4500', 'action': 'Manual Review'},
            'MEDIUM': {'score': 50, 'color': '#FFA500', 'action': 'Enhanced Monitoring'},
            'LOW': {'score': 30, 'color': '#32CD32', 'action': 'Standard Monitoring'},
            'MINIMAL': {'score': 10, 'color': '#00CED1', 'action': 'Routine Check'}
        }
    
    def render_dashboard(self, session_data: Dict[str, Any]):
        """Render the main fraud detection dashboard"""
        st.title("🛡️ VOXCRYPT Fraud Detection Dashboard")
        st.markdown("**Real-time fraud monitoring and analysis for fraud analysts**")
        
        # Dashboard metrics
        self._render_metrics_overview(session_data)
        
        # Real-time alerts section
        self._render_real_time_alerts(session_data)
        
        # Multimodal evidence section
        self._render_multimodal_evidence(session_data)
        
        # Risk analysis section
        self._render_risk_analysis(session_data)
        
        # Synthetic scenarios section
        self._render_synthetic_scenarios(session_data)
        
        # Compliance monitoring
        self._render_compliance_monitoring(session_data)
    
    def _render_metrics_overview(self, session_data: Dict[str, Any]):
        """Render key metrics overview"""
        st.markdown("### 📊 Real-Time Metrics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_alerts = len(session_data.get('active_alerts', []))
            st.metric(
                label="Active Alerts",
                value=total_alerts,
                delta=f"+{total_alerts - session_data.get('previous_alerts', 0)}"
            )
        
        with col2:
            high_risk_count = len([a for a in session_data.get('active_alerts', []) 
                                 if a.get('risk_level') in ['CRITICAL', 'HIGH']])
            st.metric(
                label="High Risk Alerts",
                value=high_risk_count,
                delta=f"+{high_risk_count - session_data.get('previous_high_risk', 0)}"
            )
        
        with col3:
            avg_risk_score = np.mean([a.get('risk_score', 0) for a in session_data.get('active_alerts', [])])
            st.metric(
                label="Average Risk Score",
                value=f"{avg_risk_score:.1f}",
                delta=f"{avg_risk_score - session_data.get('previous_avg_risk', 0):.1f}"
            )
        
        with col4:
            false_positive_rate = session_data.get('false_positive_rate', 0.05)
            st.metric(
                label="False Positive Rate",
                value=f"{false_positive_rate:.1%}",
                delta=f"-{false_positive_rate - session_data.get('previous_fp_rate', 0.05):.1%}"
            )
    
    def _render_real_time_alerts(self, session_data: Dict[str, Any]):
        """Render real-time alerts section"""
        st.markdown("### 🚨 Real-Time Alerts")
        
        alerts = session_data.get('active_alerts', [])
        if not alerts:
            st.info("No active alerts at this time")
            return
        
        # Filter options
        col1, col2, col3 = st.columns(3)
        with col1:
            risk_filter = st.selectbox("Filter by Risk Level", 
                                     ["All"] + list(self.risk_levels.keys()))
        with col2:
            category_filter = st.selectbox("Filter by Category", 
                                         ["All"] + list(self.alert_categories.keys()))
        with col3:
            time_filter = st.selectbox("Time Range", 
                                     ["Last Hour", "Last 24 Hours", "Last Week"])
        
        # Filter alerts
        filtered_alerts = self._filter_alerts(alerts, risk_filter, category_filter, time_filter)
        
        # Display alerts
        for alert in filtered_alerts:
            self._render_alert_card(alert)
    
    def _render_alert_card(self, alert: Dict[str, Any]):
        """Render individual alert card"""
        category_info = self.alert_categories.get(alert.get('category', 'SUSPICIOUS_PATTERN'), {})
        risk_info = self.risk_levels.get(alert.get('risk_level', 'LOW'), {})
        
        with st.container():
            st.markdown(f"""
            <div style="
                border-left: 4px solid {risk_info['color']};
                padding: 1rem;
                margin: 0.5rem 0;
                background-color: #f8f9fa;
                border-radius: 0.5rem;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            ">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <h4 style="margin: 0; color: {risk_info['color']};">
                        {category_info['icon']} {alert.get('title', 'Suspicious Activity')}
                    </h4>
                    <span style="
                        background-color: {risk_info['color']};
                        color: white;
                        padding: 0.25rem 0.5rem;
                        border-radius: 0.25rem;
                        font-size: 0.8rem;
                    ">
                        {alert.get('risk_level', 'LOW')}
                    </span>
                </div>
                <p style="margin: 0.5rem 0; color: #666;">
                    {alert.get('description', 'No description available')}
                </p>
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <small style="color: #888;">
                        {alert.get('timestamp', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))}
                    </small>
                    <div>
                        <button style="
                            background-color: #007bff;
                            color: white;
                            border: none;
                            padding: 0.25rem 0.5rem;
                            border-radius: 0.25rem;
                            margin-right: 0.5rem;
                            cursor: pointer;
                        ">Investigate</button>
                        <button style="
                            background-color: #6c757d;
                            color: white;
                            border: none;
                            padding: 0.25rem 0.5rem;
                            border-radius: 0.25rem;
                            cursor: pointer;
                        ">Dismiss</button>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    def _render_multimodal_evidence(self, session_data: Dict[str, Any]):
        """Render multimodal evidence section"""
        st.markdown("### 🔍 Multimodal Evidence Analysis")
        
        # Create tabs for different evidence types
        tab1, tab2, tab3, tab4 = st.tabs(["📝 Transaction Details", "🎤 Voice Analysis", "🖼️ ID Verification", "📊 Behavioral Patterns"])
        
        with tab1:
            self._render_transaction_evidence(session_data)
        
        with tab2:
            self._render_voice_evidence(session_data)
        
        with tab3:
            self._render_image_evidence(session_data)
        
        with tab4:
            self._render_behavioral_evidence(session_data)
    
    def _render_transaction_evidence(self, session_data: Dict[str, Any]):
        """Render transaction evidence"""
        transaction_data = session_data.get('transaction_data', {})
        
        if not transaction_data:
            st.info("No transaction data available")
            return
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Transaction Summary**")
            st.json({
                "Amount": f"${transaction_data.get('amount', 0):,.2f}",
                "Currency": transaction_data.get('currency', 'USD'),
                "Timestamp": transaction_data.get('timestamp', 'N/A'),
                "Location": transaction_data.get('location', 'N/A'),
                "Merchant": transaction_data.get('merchant', 'N/A')
            })
        
        with col2:
            st.markdown("**Risk Indicators**")
            risk_indicators = transaction_data.get('risk_indicators', [])
            for indicator in risk_indicators:
                st.markdown(f"• {indicator}")
    
    def _render_voice_evidence(self, session_data: Dict[str, Any]):
        """Render voice analysis evidence"""
        voice_data = session_data.get('voice_analysis', {})
        
        if not voice_data:
            st.info("No voice analysis data available")
            return
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Voice Analysis Results**")
            
            # Stress level gauge
            stress_score = voice_data.get('stress_score', 0)
            fig = go.Figure(go.Indicator(
                mode = "gauge+number+delta",
                value = stress_score,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Stress Level"},
                delta = {'reference': 50},
                gauge = {
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 50], 'color': "lightgray"},
                        {'range': [50, 80], 'color': "yellow"},
                        {'range': [80, 100], 'color': "red"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 80
                    }
                }
            ))
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("**Voice Characteristics**")
            st.json({
                "Stress Score": f"{voice_data.get('stress_score', 0):.2f}",
                "Spoofing Score": f"{voice_data.get('spoofing_score', 0):.2f}",
                "Confidence": f"{voice_data.get('confidence', 0):.2f}",
                "Duration": f"{voice_data.get('duration', 0):.2f}s",
                "Quality": voice_data.get('quality', 'Unknown')
            })
    
    def _render_image_evidence(self, session_data: Dict[str, Any]):
        """Render image analysis evidence"""
        image_data = session_data.get('image_analysis', {})
        
        if not image_data:
            st.info("No image analysis data available")
            return
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Image Analysis Results**")
            
            # Forgery detection chart
            forgery_score = image_data.get('forgery_score', 0)
            deepfake_score = image_data.get('deepfake_score', 0)
            
            fig = go.Figure(data=[
                go.Bar(name='Forgery Score', x=['Forgery'], y=[forgery_score], marker_color='red'),
                go.Bar(name='Deepfake Score', x=['Deepfake'], y=[deepfake_score], marker_color='blue')
            ])
            fig.update_layout(
                title="Image Authenticity Analysis",
                yaxis_title="Score",
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("**Image Characteristics**")
            st.json({
                "Forgery Score": f"{forgery_score:.2f}",
                "Deepfake Score": f"{deepfake_score:.2f}",
                "Resolution": image_data.get('resolution', 'Unknown'),
                "Format": image_data.get('format', 'Unknown'),
                "File Size": f"{image_data.get('file_size', 0)} KB"
            })
    
    def _render_behavioral_evidence(self, session_data: Dict[str, Any]):
        """Render behavioral analysis evidence"""
        behavioral_data = session_data.get('behavioral_analysis', {})
        
        if not behavioral_data:
            st.info("No behavioral analysis data available")
            return
        
        # Behavioral patterns chart
        patterns = behavioral_data.get('patterns', {})
        if patterns:
            fig = px.bar(
                x=list(patterns.keys()),
                y=list(patterns.values()),
                title="Behavioral Pattern Analysis",
                labels={'x': 'Pattern Type', 'y': 'Score'}
            )
            st.plotly_chart(fig, use_container_width=True)
    
    def _render_risk_analysis(self, session_data: Dict[str, Any]):
        """Render risk analysis section"""
        st.markdown("### 📈 Risk Analysis")
        
        risk_data = session_data.get('risk_analysis', {})
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Risk score distribution
            risk_scores = risk_data.get('risk_scores', [])
            if risk_scores:
                fig = px.histogram(
                    x=risk_scores,
                    title="Risk Score Distribution",
                    labels={'x': 'Risk Score', 'y': 'Frequency'},
                    nbins=20
                )
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Risk trend over time
            risk_trend = risk_data.get('risk_trend', [])
            if risk_trend:
                fig = px.line(
                    x=list(range(len(risk_trend))),
                    y=risk_trend,
                    title="Risk Trend Over Time",
                    labels={'x': 'Time', 'y': 'Risk Score'}
                )
                st.plotly_chart(fig, use_container_width=True)
    
    def _render_synthetic_scenarios(self, session_data: Dict[str, Any]):
        """Render synthetic fraud scenarios section"""
        st.markdown("### 🎭 Synthetic Fraud Scenarios")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Generate Test Scenarios**")
            if st.button("Generate Phishing Scenarios", key="gen_phishing"):
                st.session_state['generating_scenarios'] = 'phishing'
            
            if st.button("Generate Voice Spoofing Scenarios", key="gen_voice"):
                st.session_state['generating_scenarios'] = 'voice'
            
            if st.button("Generate Image Forgery Scenarios", key="gen_image"):
                st.session_state['generating_scenarios'] = 'image'
        
        with col2:
            st.markdown("**Scenario Testing Results**")
            scenarios = session_data.get('synthetic_scenarios', [])
            if scenarios:
                for scenario in scenarios[:5]:  # Show first 5
                    st.markdown(f"• {scenario.get('name', 'Unknown Scenario')} - {scenario.get('status', 'Unknown')}")
            else:
                st.info("No scenarios generated yet")
    
    def _render_compliance_monitoring(self, session_data: Dict[str, Any]):
        """Render compliance monitoring section"""
        st.markdown("### 📋 Compliance Monitoring")
        
        compliance_data = session_data.get('compliance_data', {})
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**KYC Status**")
            kyc_status = compliance_data.get('kyc_status', 'PENDING')
            status_color = {'VERIFIED': 'green', 'CONDITIONAL': 'orange', 'REJECTED': 'red'}.get(kyc_status, 'gray')
            st.markdown(f"<span style='color: {status_color}; font-weight: bold;'>{kyc_status}</span>", unsafe_allow_html=True)
        
        with col2:
            st.markdown("**AML Status**")
            aml_status = compliance_data.get('aml_status', 'LOW')
            status_color = {'LOW': 'green', 'MEDIUM': 'orange', 'HIGH': 'red', 'CRITICAL': 'darkred'}.get(aml_status, 'gray')
            st.markdown(f"<span style='color: {status_color}; font-weight: bold;'>{aml_status}</span>", unsafe_allow_html=True)
        
        with col3:
            st.markdown("**GDPR Status**")
            gdpr_status = compliance_data.get('gdpr_status', 'COMPLIANT')
            status_color = {'COMPLIANT': 'green', 'NON_COMPLIANT': 'red'}.get(gdpr_status, 'gray')
            st.markdown(f"<span style='color: {status_color}; font-weight: bold;'>{gdpr_status}</span>", unsafe_allow_html=True)
    
    def _filter_alerts(self, alerts: List[Dict], risk_filter: str, category_filter: str, time_filter: str) -> List[Dict]:
        """Filter alerts based on criteria"""
        filtered = alerts
        
        if risk_filter != "All":
            filtered = [a for a in filtered if a.get('risk_level') == risk_filter]
        
        if category_filter != "All":
            filtered = [a for a in filtered if a.get('category') == category_filter]
        
        # Time filtering would be implemented based on timestamp
        return filtered
    
    def generate_dashboard_data(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate dashboard data from analysis results"""
        # Handle None analysis_results
        if analysis_results is None:
            analysis_results = {}
        
        dashboard_data = {
            'active_alerts': self._generate_alerts(analysis_results),
            'transaction_data': analysis_results.get('transaction_data', {}),
            'voice_analysis': analysis_results.get('audio_scores', {}),
            'image_analysis': analysis_results.get('image_scores', {}),
            'risk_analysis': self._generate_risk_analysis(analysis_results),
            'compliance_data': analysis_results.get('compliance_data', {}),
            'synthetic_scenarios': analysis_results.get('synthetic_scenarios', [])
        }
        
        return dashboard_data
    
    def _generate_alerts(self, analysis_results: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate alerts from analysis results"""
        alerts = []
        
        # Handle None analysis_results
        if analysis_results is None:
            analysis_results = {}
        
        # Check for high fraud probability
        fraud_prob = analysis_results.get('fraud_probability', 0)
        if fraud_prob > 0.8:
            alerts.append({
                'id': f"alert_{len(alerts)}",
                'title': 'High Fraud Probability Detected',
                'description': f'Transaction shows {fraud_prob:.1%} fraud probability',
                'category': 'HIGH_RISK_TRANSACTION',
                'risk_level': 'CRITICAL',
                'risk_score': fraud_prob * 100,
                'timestamp': datetime.now().isoformat()
            })
        
        # Check for suspicious text patterns
        text_risk = analysis_results.get('text_risk', {})
        if text_risk.get('risk_score', 0) > 0.7:
            alerts.append({
                'id': f"alert_{len(alerts)}",
                'title': 'Suspicious Text Pattern',
                'description': 'Text analysis indicates potential fraud indicators',
                'category': 'SUSPICIOUS_PATTERN',
                'risk_level': 'HIGH',
                'risk_score': text_risk.get('risk_score', 0) * 100,
                'timestamp': datetime.now().isoformat()
            })
        
        return alerts
    
    def _generate_risk_analysis(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate risk analysis data"""
        # Handle None analysis_results
        if analysis_results is None:
            analysis_results = {}
        
        return {
            'risk_scores': [analysis_results.get('fraud_probability', 0) * 100],
            'risk_trend': [0.3, 0.4, 0.5, 0.6, analysis_results.get('fraud_probability', 0)],
            'behavioral_patterns': {
                'Typing Speed': 0.7,
                'Mouse Movement': 0.5,
                'Navigation Pattern': 0.8
            }
        }
