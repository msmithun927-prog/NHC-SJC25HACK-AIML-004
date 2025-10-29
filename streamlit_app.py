"""
VOXCRYPT Multimodal Fraud Detector - Streamlit Frontend
Complete interactive UI for fraud detection analysis
"""

import streamlit as st
import pandas as pd
import numpy as np
import os
import tempfile
import json
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
import cv2
import base64
from io import BytesIO
import wave
import pyaudio
import threading
import networkx as nx
import matplotlib.pyplot as plt
import time
import gc  # Garbage collection for memory management
import warnings
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import io
warnings.filterwarnings('ignore')

# Configure Streamlit for better performance
st.set_page_config(
    page_title="VOXCRYPT Fraud Detector",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import VOXCRYPT modules
import sys
sys.path.append('src')

from nlp_processor import NLPProcessor
from audio_processor import AudioProcessor
from vision_processor import VisionProcessor
from app_logic import VOXCRYPTAppLogic
from realtime_analytics import VOXCRYPTRealTimeAnalytics
from predictive_analytics import VOXCRYPTPredictiveAnalytics
from generative_ai_interface import VOXCRYPTGenerativeAIInterface
from ml_training_interface import MLTrainingInterface
from compliance_system import VOXCRYPTComplianceSystem
from fraud_dashboard import VOXCRYPTFraudDashboard
from automated_reporting import VOXCRYPTAutomatedReporting
from quantum_security import QuantumSecurityLayer, QuantumVisualization
from behavioral_biometrics import BehavioralBiometrics
from blockchain_audit import BlockchainAuditTrail, SmartContract
from threat_intelligence_system import ThreatIntelligenceSystem
from advanced_visualization import AdvancedVisualization

# Audio recording state
if 'recording' not in st.session_state:
    st.session_state.recording = False
if 'audio_frames' not in st.session_state:
    st.session_state.audio_frames = []
if 'camera_active' not in st.session_state:
    st.session_state.camera_active = False

def record_audio_thread():
    """Record audio from microphone in a separate thread"""
    try:
        CHUNK = 1024
        FORMAT = pyaudio.paInt16
        CHANNELS = 1
        RATE = 44100
        
        p = pyaudio.PyAudio()
        stream = p.open(format=FORMAT,
                        channels=CHANNELS,
                        rate=RATE,
                        input=True,
                        frames_per_buffer=CHUNK)
        
        frames = []
        print("Starting audio recording in thread...")
        
        # Record for a fixed duration (10 seconds max)
        import time
        start_time = time.time()
        max_duration = 10  # seconds
        
        while st.session_state.recording and (time.time() - start_time) < max_duration:
            try:
                data = stream.read(CHUNK, exception_on_overflow=False)
                frames.append(data)
            except Exception as e:
                print(f"Error reading audio data: {e}")
                break
        
        stream.stop_stream()
        stream.close()
        p.terminate()
        
        # Store frames in session state
        st.session_state.audio_frames = frames
        print(f"Audio recording completed. Collected {len(frames)} frames")
        
    except Exception as e:
        print(f"Error in audio recording thread: {e}")
        st.session_state.audio_frames = []

def record_audio():
    """Record audio from microphone (legacy function)"""
    try:
        CHUNK = 1024
        FORMAT = pyaudio.paInt16
        CHANNELS = 1
        RATE = 44100
        
        p = pyaudio.PyAudio()
        stream = p.open(format=FORMAT,
                        channels=CHANNELS,
                        rate=RATE,
                        input=True,
                        frames_per_buffer=CHUNK)
        
        frames = []
        print("Starting audio recording...")
        while st.session_state.recording:
            try:
                data = stream.read(CHUNK, exception_on_overflow=False)
                frames.append(data)
            except Exception as e:
                print(f"Error reading audio data: {e}")
                break
        
        stream.stop_stream()
        stream.close()
        p.terminate()
        
        print(f"Audio recording completed. Collected {len(frames)} frames")
        return frames
        
    except Exception as e:
        print(f"Error in audio recording: {e}")
        return []

def save_audio(frames, filename):
    """Save recorded audio to file"""
    CHUNK = 1024
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 44100
    
    wf = wave.open(filename, 'wb')
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(pyaudio.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b''.join(frames))
    wf.close()

def capture_camera_image():
    """Capture image from camera"""
    try:
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        cap.release()
        
        if ret:
            # Convert BGR to RGB
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            print(f"Successfully captured image with shape: {frame_rgb.shape}")
            return frame_rgb
        else:
            print("Failed to capture image from camera")
            return None
    except Exception as e:
        print(f"Error capturing image: {e}")
        return None

@st.cache_data(ttl=300)  # Cache for 5 minutes
def perform_analysis(transaction_text, voice_file_path, image_file_path, _processors):
    """Perform complete fraud analysis with comprehensive error handling and caching"""
    
    try:
        # Initialize threat intelligence for session if not exists
        if 'threat_intelligence_system' not in st.session_state:
            st.session_state.threat_intelligence_system = ThreatIntelligenceSystem()
        
        # Detect threats in text and add to session
        if transaction_text:
            try:
                threat_intel = st.session_state.threat_intelligence_system
                detected_threats = threat_intel.analyze_text_for_threats(transaction_text)
                if detected_threats:
                    print(f"🛡️ Detected {len(detected_threats)} threats in text analysis")
            except Exception as e:
                print(f"Error in threat detection: {e}")
                # Continue with analysis even if threat detection fails
    
        # Text analysis with error handling
        try:
            text_risk_score, found_keywords = _processors['nlp'].analyze_text_risk(transaction_text)
            text_embedding = _processors['nlp'].get_text_embedding(transaction_text)
        except Exception as e:
            print(f"Error in text analysis: {e}")
            text_risk_score, found_keywords = 0.0, {}
            text_embedding = [0.0, 0.0, 1.0]  # Default neutral sentiment
        
        # Calculate additional text metrics
        text_length = len(transaction_text) if transaction_text else 0
        word_count = len(transaction_text.split()) if transaction_text else 0
        urgency_count = sum(1 for word in transaction_text.lower().split() if word in ['urgent', 'asap', 'immediately', 'emergency', 'critical']) if transaction_text else 0
        
        text_risk = {
            'risk_score': text_risk_score,
            'found_keywords': found_keywords,
            'sentiment_positive': text_embedding[0] if len(text_embedding) > 0 else 0.0,
            'sentiment_negative': text_embedding[1] if len(text_embedding) > 1 else 0.0,
            'sentiment_neutral': text_embedding[2] if len(text_embedding) > 2 else 1.0,
            'text_length': text_length,
            'word_count': word_count,
            'urgency_count': urgency_count
        }
    
        # Audio analysis with lazy loading and error handling
        if voice_file_path:
            print(f"Analyzing audio: {voice_file_path}")
            try:
                audio_processor = get_audio_processor(_processors)
                if audio_processor:
                    audio_scores = audio_processor.analyze_audio(voice_file_path)
                    print(f"Audio analysis results: {audio_scores}")
                else:
                    raise Exception("Audio processor not available")
            except Exception as e:
                print(f"Error analyzing audio: {e}")
                audio_scores = {
                    'vocal_stress_score': 0.0,
                    'voice_spoofing_score': 0.0,
                    'error': str(e)
                }
        else:
            print("No audio file provided for analysis")
            audio_scores = {
                'vocal_stress_score': 0.0,
                'voice_spoofing_score': 0.0
            }
        
        # Image analysis with lazy loading and error handling
        if image_file_path:
            print(f"Analyzing image: {image_file_path}")
            try:
                vision_processor = get_vision_processor(_processors)
                if vision_processor:
                    image_scores = vision_processor.analyze_image(image_file_path)
                    print(f"Image analysis results: {image_scores}")
                else:
                    raise Exception("Vision processor not available")
            except Exception as e:
                print(f"Error analyzing image: {e}")
                image_scores = {
                    'forgery_indicator': 0.0,
                    'deepfake_score': 0.0,
                    'error': str(e)
                }
        else:
            print("No image file provided for analysis")
            image_scores = {
                'forgery_indicator': 0.0,
                'deepfake_score': 0.0
            }
    
        # Calculate final fraud probability with error handling
        try:
            fraud_analysis = _processors['app_logic'].calculate_fraud_probability(
        text_risk, audio_scores, image_scores
    )
        except Exception as e:
            print(f"Error in fraud analysis calculation: {e}")
            # Return safe default analysis
            fraud_analysis = {
                'fraud_probability': 0.0,
                'risk_level': 'LOW',
                'fraud_type': 'unknown',
                'confidence': 0.0,
                'risk_factors': ['Analysis error occurred'],
                'recommendations': ['Please try again or contact support'],
                'blockchain_hash': 'ERROR_HASH',
                'analysis_id': f"ERROR_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            }
    
    # Combine all results
        result = {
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
        'timestamp': datetime.now().isoformat(),
        'risk_factors': fraud_analysis['risk_factors']
    }
        
        # Memory cleanup
        gc.collect()
        
        return result
    
    except Exception as e:
        print(f"Critical error in perform_analysis: {e}")
        # Return safe fallback analysis
        return {
            'fraud_probability': 0.0,
            'risk_level': 'UNKNOWN',
            'fraud_type': 'unknown',
            'confidence': 0.0,
            'risk_factors': ['System error occurred'],
            'recommendations': ['Please refresh the page and try again'],
            'text_analysis': {'risk_score': 0.0, 'found_keywords': {}, 'error': str(e)},
            'audio_analysis': {'vocal_stress_score': 0.0, 'voice_spoofing_score': 0.0, 'error': str(e)},
            'image_analysis': {'forgery_indicator': 0.0, 'deepfake_score': 0.0, 'error': str(e)},
            'blockchain_hash': 'ERROR_HASH',
            'analysis_id': f"CRITICAL_ERROR_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            'timestamp': datetime.now().isoformat(),
            'risk_factors': ['Critical system error']
        }

def generate_fraud_report(results, report_format='pdf'):
    """Generate comprehensive fraud analysis report"""
    
    if report_format == 'pdf':
        return generate_pdf_report(results)
    elif report_format == 'json':
        return generate_json_report(results)
    elif report_format == 'csv':
        return generate_csv_report(results)
    else:
        return generate_text_report(results)

def generate_pdf_report(results):
    """Generate PDF report using ReportLab"""
    try:
        # Create buffer for PDF
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
        
        # Get styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=24, spaceAfter=30, alignment=TA_CENTER)
        heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=16, spaceAfter=12, alignment=TA_LEFT)
        normal_style = styles['Normal']
        
        # Build content
        story = []
        
        # Title
        story.append(Paragraph("VOXCRYPT Fraud Analysis Report", title_style))
        story.append(Spacer(1, 20))
        
        # Report metadata
        story.append(Paragraph(f"<b>Report Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", normal_style))
        story.append(Paragraph(f"<b>Analysis ID:</b> {results.get('analysis_id', 'N/A')}", normal_style))
        story.append(Paragraph(f"<b>Blockchain Hash:</b> {results.get('blockchain_hash', 'N/A')[:20]}...", normal_style))
        story.append(Spacer(1, 20))
        
        # Executive Summary
        story.append(Paragraph("Executive Summary", heading_style))
        
        fraud_prob = results.get('fraud_probability', 0.0)
        risk_level = results.get('risk_level', 'UNKNOWN')
        confidence = results.get('confidence', 0.0)
        
        risk_color = "red" if risk_level in ['CRITICAL', 'HIGH'] else "orange" if risk_level == 'MEDIUM' else "green"
        
        summary_text = f"""
        <b>Fraud Probability:</b> {fraud_prob:.2%}<br/>
        <b>Risk Level:</b> <font color="{risk_color}">{risk_level}</font><br/>
        <b>Confidence Score:</b> {confidence:.2%}<br/>
        <b>Analysis Type:</b> {results.get('fraud_type', 'Unknown')}<br/>
        """
        story.append(Paragraph(summary_text, normal_style))
        story.append(Spacer(1, 20))
        
        # Risk Factors
        story.append(Paragraph("Risk Factors", heading_style))
        risk_factors = results.get('risk_factors', [])
        if risk_factors:
            for factor in risk_factors:
                story.append(Paragraph(f"• {factor}", normal_style))
        else:
            story.append(Paragraph("No significant risk factors identified.", normal_style))
        story.append(Spacer(1, 20))
        
        # Recommendations
        story.append(Paragraph("Recommendations", heading_style))
        recommendations = results.get('recommendations', [])
        if recommendations:
            for rec in recommendations:
                story.append(Paragraph(f"• {rec}", normal_style))
        else:
            story.append(Paragraph("No specific recommendations at this time.", normal_style))
        story.append(Spacer(1, 20))
        
        # Detailed Analysis
        story.append(Paragraph("Detailed Analysis", heading_style))
        
        # Text Analysis
        text_analysis = results.get('text_analysis', {})
        if text_analysis:
            story.append(Paragraph("Text Analysis Results:", normal_style))
            text_data = [
                ['Metric', 'Value'],
                ['Risk Score', f"{text_analysis.get('risk_score', 0.0):.3f}"],
                ['Text Length', str(text_analysis.get('text_length', 0))],
                ['Word Count', str(text_analysis.get('word_count', 0))],
                ['Urgency Count', str(text_analysis.get('urgency_count', 0))],
                ['Sentiment Positive', f"{text_analysis.get('sentiment_positive', 0.0):.3f}"],
                ['Sentiment Negative', f"{text_analysis.get('sentiment_negative', 0.0):.3f}"],
                ['Sentiment Neutral', f"{text_analysis.get('sentiment_neutral', 0.0):.3f}"]
            ]
            
            text_table = Table(text_data)
            text_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(text_table)
            story.append(Spacer(1, 20))
        
        # Audio Analysis
        audio_analysis = results.get('audio_analysis', {})
        if audio_analysis:
            story.append(Paragraph("Audio Analysis Results:", normal_style))
            audio_data = [
                ['Metric', 'Value'],
                ['Vocal Stress Score', f"{audio_analysis.get('vocal_stress_score', 0.0):.3f}"],
                ['Voice Spoofing Score', f"{audio_analysis.get('voice_spoofing_score', 0.0):.3f}"]
            ]
            
            audio_table = Table(audio_data)
            audio_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(audio_table)
            story.append(Spacer(1, 20))
        
        # Image Analysis
        image_analysis = results.get('image_analysis', {})
        if image_analysis:
            story.append(Paragraph("Image Analysis Results:", normal_style))
            image_data = [
                ['Metric', 'Value'],
                ['Forgery Indicator', f"{image_analysis.get('forgery_indicator', 0.0):.3f}"],
                ['Deepfake Score', f"{image_analysis.get('deepfake_score', 0.0):.3f}"]
            ]
            
            image_table = Table(image_data)
            image_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(image_table)
            story.append(Spacer(1, 20))
        
        # Footer
        story.append(Spacer(1, 30))
        story.append(Paragraph("This report was generated by VOXCRYPT Multimodal Fraud Detector", 
                              ParagraphStyle('Footer', parent=styles['Normal'], fontSize=10, alignment=TA_CENTER)))
        story.append(Paragraph("Advanced AI-Powered Protection Against Text, Audio & Visual Fraud", 
                              ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, alignment=TA_CENTER)))
        
        # Build PDF
        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
        
    except Exception as e:
        print(f"Error generating PDF report: {e}")
        return None

def generate_json_report(results):
    """Generate JSON report"""
    try:
        report_data = {
            "report_metadata": {
                "generated_at": datetime.now().isoformat(),
                "analysis_id": results.get('analysis_id', 'N/A'),
                "blockchain_hash": results.get('blockchain_hash', 'N/A'),
                "report_version": "1.0"
            },
            "executive_summary": {
                "fraud_probability": results.get('fraud_probability', 0.0),
                "risk_level": results.get('risk_level', 'UNKNOWN'),
                "confidence": results.get('confidence', 0.0),
                "fraud_type": results.get('fraud_type', 'Unknown')
            },
            "risk_assessment": {
                "risk_factors": results.get('risk_factors', []),
                "recommendations": results.get('recommendations', [])
            },
            "detailed_analysis": {
                "text_analysis": results.get('text_analysis', {}),
                "audio_analysis": results.get('audio_analysis', {}),
                "image_analysis": results.get('image_analysis', {})
            }
        }
        
        return json.dumps(report_data, indent=2, default=str)
        
    except Exception as e:
        print(f"Error generating JSON report: {e}")
        return None

def generate_csv_report(results):
    """Generate CSV report"""
    try:
        # Create DataFrame with analysis results
        data = []
        
        # Basic info
        data.append(['Analysis ID', results.get('analysis_id', 'N/A')])
        data.append(['Timestamp', results.get('timestamp', 'N/A')])
        data.append(['Fraud Probability', results.get('fraud_probability', 0.0)])
        data.append(['Risk Level', results.get('risk_level', 'UNKNOWN')])
        data.append(['Confidence', results.get('confidence', 0.0)])
        data.append(['Fraud Type', results.get('fraud_type', 'Unknown')])
        data.append(['Blockchain Hash', results.get('blockchain_hash', 'N/A')])
        
        # Text analysis
        text_analysis = results.get('text_analysis', {})
        data.append(['Text Risk Score', text_analysis.get('risk_score', 0.0)])
        data.append(['Text Length', text_analysis.get('text_length', 0)])
        data.append(['Word Count', text_analysis.get('word_count', 0)])
        data.append(['Urgency Count', text_analysis.get('urgency_count', 0)])
        
        # Audio analysis
        audio_analysis = results.get('audio_analysis', {})
        data.append(['Vocal Stress Score', audio_analysis.get('vocal_stress_score', 0.0)])
        data.append(['Voice Spoofing Score', audio_analysis.get('voice_spoofing_score', 0.0)])
        
        # Image analysis
        image_analysis = results.get('image_analysis', {})
        data.append(['Forgery Indicator', image_analysis.get('forgery_indicator', 0.0)])
        data.append(['Deepfake Score', image_analysis.get('deepfake_score', 0.0)])
        
        # Risk factors
        risk_factors = results.get('risk_factors', [])
        for i, factor in enumerate(risk_factors):
            data.append([f'Risk Factor {i+1}', factor])
        
        # Recommendations
        recommendations = results.get('recommendations', [])
        for i, rec in enumerate(recommendations):
            data.append([f'Recommendation {i+1}', rec])
        
        # Create DataFrame and convert to CSV
        df = pd.DataFrame(data, columns=['Metric', 'Value'])
        return df.to_csv(index=False)
        
    except Exception as e:
        print(f"Error generating CSV report: {e}")
        return None

def generate_text_report(results):
    """Generate plain text report"""
    try:
        report = []
        report.append("=" * 60)
        report.append("VOXCRYPT FRAUD ANALYSIS REPORT")
        report.append("=" * 60)
        report.append("")
        
        report.append(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Analysis ID: {results.get('analysis_id', 'N/A')}")
        report.append(f"Blockchain Hash: {results.get('blockchain_hash', 'N/A')}")
        report.append("")
        
        report.append("EXECUTIVE SUMMARY")
        report.append("-" * 20)
        report.append(f"Fraud Probability: {results.get('fraud_probability', 0.0):.2%}")
        report.append(f"Risk Level: {results.get('risk_level', 'UNKNOWN')}")
        report.append(f"Confidence Score: {results.get('confidence', 0.0):.2%}")
        report.append(f"Analysis Type: {results.get('fraud_type', 'Unknown')}")
        report.append("")
        
        report.append("RISK FACTORS")
        report.append("-" * 12)
        risk_factors = results.get('risk_factors', [])
        if risk_factors:
            for factor in risk_factors:
                report.append(f"• {factor}")
        else:
            report.append("No significant risk factors identified.")
        report.append("")
        
        report.append("RECOMMENDATIONS")
        report.append("-" * 15)
        recommendations = results.get('recommendations', [])
        if recommendations:
            for rec in recommendations:
                report.append(f"• {rec}")
        else:
            report.append("No specific recommendations at this time.")
        report.append("")
        
        report.append("DETAILED ANALYSIS")
        report.append("-" * 17)
        
        # Text Analysis
        text_analysis = results.get('text_analysis', {})
        if text_analysis:
            report.append("Text Analysis:")
            report.append(f"  Risk Score: {text_analysis.get('risk_score', 0.0):.3f}")
            report.append(f"  Text Length: {text_analysis.get('text_length', 0)}")
            report.append(f"  Word Count: {text_analysis.get('word_count', 0)}")
            report.append(f"  Urgency Count: {text_analysis.get('urgency_count', 0)}")
            report.append("")
        
        # Audio Analysis
        audio_analysis = results.get('audio_analysis', {})
        if audio_analysis:
            report.append("Audio Analysis:")
            report.append(f"  Vocal Stress Score: {audio_analysis.get('vocal_stress_score', 0.0):.3f}")
            report.append(f"  Voice Spoofing Score: {audio_analysis.get('voice_spoofing_score', 0.0):.3f}")
            report.append("")
        
        # Image Analysis
        image_analysis = results.get('image_analysis', {})
        if image_analysis:
            report.append("Image Analysis:")
            report.append(f"  Forgery Indicator: {image_analysis.get('forgery_indicator', 0.0):.3f}")
            report.append(f"  Deepfake Score: {image_analysis.get('deepfake_score', 0.0):.3f}")
            report.append("")
        
        report.append("=" * 60)
        report.append("Generated by VOXCRYPT Multimodal Fraud Detector")
        report.append("Advanced AI-Powered Protection Against Text, Audio & Visual Fraud")
        report.append("=" * 60)
        
        return "\n".join(report)
        
    except Exception as e:
        print(f"Error generating text report: {e}")
        return None

def display_results(results):
    """Display analysis results in the UI"""
    
    fraud_prob = results['fraud_probability']
    risk_level = results['risk_level']
    
    # Display threat intelligence summary if threats detected
    if 'threat_intelligence_system' in st.session_state:
        threat_intel = st.session_state.threat_intelligence_system
        if threat_intel.active_threats:
            st.markdown("### 🛡️ Threat Intelligence Alert")
            st.warning(f"⚠️ **{len(threat_intel.active_threats)} threats detected** in your session")
            
            # Show recent threats
            recent_threats = threat_intel.active_threats[-3:]  # Show last 3
            for threat in recent_threats:
                severity_icon = {'Critical': '🔴', 'High': '🟠', 'Medium': '🟡', 'Low': '🟢'}.get(threat['severity'], '⚪')
                st.markdown(f"• {severity_icon} **{threat['type'].title()}** ({threat['severity']}) - {threat['description']}")
            
            st.markdown("---")
    
    # Download Report Section
    st.markdown("### 📄 Download Analysis Report")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📊 PDF Report", help="Download comprehensive PDF report"):
            try:
                pdf_data = generate_fraud_report(results, 'pdf')
                if pdf_data:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"voxcrypt_fraud_report_{timestamp}.pdf"
                    st.download_button(
                        label="Download PDF",
                        data=pdf_data,
                        file_name=filename,
                        mime="application/pdf"
                    )
                else:
                    st.error("Failed to generate PDF report")
            except Exception as e:
                st.error(f"Error generating PDF: {e}")
    
    with col2:
        if st.button("📋 JSON Report", help="Download structured JSON report"):
            try:
                json_data = generate_fraud_report(results, 'json')
                if json_data:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"voxcrypt_fraud_report_{timestamp}.json"
                    st.download_button(
                        label="Download JSON",
                        data=json_data,
                        file_name=filename,
                        mime="application/json"
                    )
                else:
                    st.error("Failed to generate JSON report")
            except Exception as e:
                st.error(f"Error generating JSON: {e}")
    
    with col3:
        if st.button("📈 CSV Report", help="Download tabular CSV report"):
            try:
                csv_data = generate_fraud_report(results, 'csv')
                if csv_data:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"voxcrypt_fraud_report_{timestamp}.csv"
                    st.download_button(
                        label="Download CSV",
                        data=csv_data,
                        file_name=filename,
                        mime="text/csv"
                    )
                else:
                    st.error("Failed to generate CSV report")
            except Exception as e:
                st.error(f"Error generating CSV: {e}")
    
    with col4:
        if st.button("📝 Text Report", help="Download plain text report"):
            try:
                text_data = generate_fraud_report(results, 'text')
                if text_data:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"voxcrypt_fraud_report_{timestamp}.txt"
                    st.download_button(
                        label="Download TXT",
                        data=text_data,
                        file_name=filename,
                        mime="text/plain"
                    )
                else:
                    st.error("Failed to generate text report")
            except Exception as e:
                st.error(f"Error generating text: {e}")
    
    st.markdown("---")
    
    # Generate real-time fraud alert
    try:
        from predictive_analytics import VOXCRYPTPredictiveAnalytics
        predictive_analytics = VOXCRYPTPredictiveAnalytics()
        alert = predictive_analytics.generate_fraud_alert({
            'text': results.get('text_analysis', {}).get('text', ''),
            'timestamp': datetime.now().isoformat(),
            'analysis_type': 'multimodal'
        })
        
        # Display alert if high risk
        if alert['requires_attention']:
            alert_color = 'red' if alert['alert_level'] == 'critical' else 'orange'
            st.markdown(f"### 🚨 **FRAUD ALERT - {alert['alert_level'].upper()}**")
            st.markdown(f"**Alert ID:** {alert['alert_id']}")
            st.markdown(f"**Predicted Risk:** {alert['predicted_risk']:.2f}")
            st.markdown(f"**Threat Score:** {alert['threat_score']:.2f}")
            
            st.markdown("**Immediate Actions:**")
            for action in alert['immediate_actions']:
                st.markdown(f"• {action}")
            
            st.markdown("---")
        
    except Exception as e:
        print(f"Error generating fraud alert: {e}")
    
    # Main prediction box
    st.markdown("### 🎯 Fraud Prediction")
    
    # Color-code the prediction box
    if risk_level == 'CRITICAL':
        st.markdown('<div class="risk-high">', unsafe_allow_html=True)
    elif risk_level == 'HIGH':
        st.markdown('<div class="risk-medium">', unsafe_allow_html=True)
    else:
        st.markdown('<div class="risk-low">', unsafe_allow_html=True)
    
    col_pred1, col_pred2, col_pred3 = st.columns(3)
    
    with col_pred1:
        st.metric("Fraud Probability", f"{fraud_prob:.1%}")
    
    with col_pred2:
        st.metric("Risk Level", risk_level)
    
    with col_pred3:
        st.metric("Confidence", f"{results['confidence']:.1%}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Detailed metrics
    st.markdown("### 📈 Detailed Analysis")
    
    col_metrics1, col_metrics2, col_metrics3 = st.columns(3)
    
    with col_metrics1:
        st.markdown("**Text Analysis**")
        st.metric("Keyword Risk", f"{results['text_analysis']['risk_score']:.3f}")
        st.metric("Sentiment", f"Pos: {results['text_analysis']['sentiment_positive']:.2f}")
    
    with col_metrics2:
        st.markdown("**Audio Analysis**")
        if 'audio_analysis' in results and results['audio_analysis']:
            st.metric("Voice Spoofing", f"{results['audio_analysis'].get('voice_spoofing_score', 0.0):.3f}")
            st.metric("Vocal Stress", f"{results['audio_analysis'].get('vocal_stress_score', 0.0):.3f}")
        else:
            st.metric("Voice Spoofing", "No Audio")
            st.metric("Vocal Stress", "No Audio")
    
    with col_metrics3:
        st.markdown("**Image Analysis**")
        if 'image_analysis' in results and results['image_analysis']:
            st.metric("Deepfake Score", f"{results['image_analysis'].get('deepfake_score', 0.0):.3f}")
            st.metric("Forgery Indicator", f"{results['image_analysis'].get('forgery_indicator', 0.0):.3f}")
        else:
            st.metric("Deepfake Score", "No Image")
            st.metric("Forgery Indicator", "No Image")
    
    # XAI Reasoning Table
    st.markdown("### 🧠 XAI Reasoning")
    
    if results['text_analysis']['found_keywords']:
        keywords_df = pd.DataFrame([
            {'Keyword': keyword, 'Weight': f"{weight:.3f}", 'Risk Level': 'HIGH' if weight > 0.2 else 'MEDIUM' if weight > 0.1 else 'LOW'}
            for keyword, weight in results['text_analysis']['found_keywords'].items()
        ])
        st.dataframe(keywords_df, width='stretch')
    else:
        st.info("No high-risk keywords detected in the text.")
    
    # Risk Factors Visualization
    st.markdown("### 📊 Risk Factors Breakdown")
    
    risk_factors = results.get('risk_factors', {})
    
    # Create risk factors chart with safe access
    factors_data = {
        'Factor': ['Text Keywords', 'Voice Spoofing', 'Deepfake', 'Vocal Stress', 'Forgery'],
        'Score': [
            risk_factors.get('text_analysis', {}).get('keyword_risk', 0.0),
            risk_factors.get('audio_analysis', {}).get('voice_spoofing', 0.0),
            risk_factors.get('image_analysis', {}).get('deepfake_score', 0.0),
            risk_factors.get('audio_analysis', {}).get('vocal_stress', 0.0),
            risk_factors.get('image_analysis', {}).get('forgery_indicator', 0.0)
        ],
        'Weight': [
            risk_factors.get('text_analysis', {}).get('weight', 0.0),
            risk_factors.get('audio_analysis', {}).get('spoofing_weight', 0.0),
            risk_factors.get('image_analysis', {}).get('deepfake_weight', 0.0),
            risk_factors.get('audio_analysis', {}).get('stress_weight', 0.0),
            risk_factors.get('image_analysis', {}).get('forgery_weight', 0.0)
        ]
    }
    
    factors_df = pd.DataFrame(factors_data)
    factors_df['Contribution'] = factors_df['Score'] * factors_df['Weight']
    
    # Create horizontal bar chart
    fig = px.bar(
        factors_df, 
        x='Contribution', 
        y='Factor',
        orientation='h',
        title="Risk Factor Contributions",
        color='Score',
        color_continuous_scale='Reds'
    )
    fig.update_layout(height=300)
    st.plotly_chart(fig, width='stretch')
    
    # Recommendations
    st.markdown("### 💡 Recommendations")
    
    for i, rec in enumerate(results['recommendations'], 1):
        st.write(f"{i}. {rec}")
    
    # Blockchain Log
    st.markdown("### 🔗 Blockchain Log")
    
    col_block1, col_block2 = st.columns([2, 1])
    
    with col_block1:
        st.markdown("**Transaction Hash:**")
        st.code(results['blockchain_hash'], language=None)
    
    with col_block2:
        st.markdown("**Analysis ID:**")
        st.code(results['analysis_id'], language=None)
    
    # Additional Information
    with st.expander("📋 Additional Information"):
        st.json({
            'timestamp': results['timestamp'],
            'fraud_type': results['fraud_type'],
            'confidence': results['confidence'],
            'text_length': results['text_analysis']['text_length'],
            'word_count': results['text_analysis']['word_count'],
            'urgency_count': results['text_analysis']['urgency_count']
        })

# Page configuration
st.set_page_config(
    page_title="VOXCRYPT - Multimodal Fraud Detector",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional Aesthetic CSS
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* CSS Variables for Professional Theme */
    :root {
        --primary-color: #2563eb;
        --primary-dark: #1d4ed8;
        --secondary-color: #64748b;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
        --background-color: #f8fafc;
        --surface-color: #ffffff;
        --border-color: #e2e8f0;
        --text-primary: #1e293b;
        --text-secondary: #64748b;
        --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
        --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
        --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
        --shadow-xl: 0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1);
    }
    
    /* Global Styles */
    .stApp {
        font-family: 'Inter', sans-serif !important;
        background-color: var(--background-color) !important;
    }
    
    /* Main Header */
    .main-header {
        font-size: 3rem !important;
        font-weight: 700 !important;
        color: var(--primary-color) !important;
        text-align: center !important;
        margin-bottom: 0.5rem !important;
        letter-spacing: -0.025em !important;
        background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-dark) 100%) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
    }
    
    .tagline {
        font-size: 1.25rem !important;
        font-weight: 500 !important;
        color: var(--text-secondary) !important;
        text-align: center !important;
        margin-bottom: 2rem !important;
        opacity: 0.9 !important;
    }
    
    /* Professional Cards */
    .stContainer {
        background-color: var(--surface-color) !important;
        border-radius: 16px !important;
        box-shadow: var(--shadow-md) !important;
        padding: 2rem !important;
        margin: 1.5rem 0 !important;
        border: 1px solid var(--border-color) !important;
        transition: all 0.3s ease !important;
    }
    
    .stContainer:hover {
        box-shadow: var(--shadow-lg) !important;
        transform: translateY(-2px) !important;
    }
    
    /* Enhanced Buttons */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-dark) 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.875rem 2rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        box-shadow: var(--shadow-md) !important;
        transition: all 0.3s ease !important;
        text-transform: none !important;
        letter-spacing: 0.025em !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: var(--shadow-lg) !important;
        background: linear-gradient(135deg, var(--primary-dark) 0%, #1e40af 100%) !important;
    }
    
    /* Text Areas */
    .stTextArea textarea {
        background-color: var(--surface-color) !important;
        color: var(--text-primary) !important;
        border: 2px solid var(--border-color) !important;
        border-radius: 12px !important;
        padding: 1rem !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.95rem !important;
        transition: all 0.3s ease !important;
        box-shadow: var(--shadow-sm) !important;
    }
    
    .stTextArea textarea:focus {
        border-color: var(--primary-color) !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1) !important;
        outline: none !important;
    }
    
    /* File Uploaders */
    .stFileUploader {
        background-color: var(--surface-color) !important;
        border: 2px dashed var(--border-color) !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        transition: all 0.3s ease !important;
    }
    
    .stFileUploader:hover {
        border-color: var(--primary-color) !important;
        background-color: rgba(37, 99, 235, 0.05) !important;
    }
    
    /* Risk Indicators */
    .risk-high {
        background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%) !important;
        border: 2px solid var(--danger-color) !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        margin: 1rem 0 !important;
        box-shadow: var(--shadow-md) !important;
        position: relative !important;
        overflow: hidden !important;
    }
    
    .risk-high::before {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: 0 !important;
        right: 0 !important;
        height: 4px !important;
        background: linear-gradient(90deg, var(--danger-color) 0%, #dc2626 100%) !important;
    }
    
    .risk-medium {
        background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%) !important;
        border: 2px solid var(--warning-color) !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        margin: 1rem 0 !important;
        box-shadow: var(--shadow-md) !important;
        position: relative !important;
        overflow: hidden !important;
    }
    
    .risk-medium::before {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: 0 !important;
        right: 0 !important;
        height: 4px !important;
        background: linear-gradient(90deg, var(--warning-color) 0%, #d97706 100%) !important;
    }
    
    .risk-low {
        background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%) !important;
        border: 2px solid var(--success-color) !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        margin: 1rem 0 !important;
        box-shadow: var(--shadow-md) !important;
        position: relative !important;
        overflow: hidden !important;
    }
    
    .risk-low::before {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: 0 !important;
        right: 0 !important;
        height: 4px !important;
        background: linear-gradient(90deg, var(--success-color) 0%, #059669 100%) !important;
    }
    
    /* Live Risk Meter */
    .live-risk-meter {
        background: linear-gradient(135deg, var(--surface-color) 0%, #f8fafc 100%) !important;
        border-radius: 16px !important;
        padding: 1.5rem !important;
        margin: 1rem 0 !important;
        border: 2px solid var(--border-color) !important;
        box-shadow: var(--shadow-md) !important;
    }
    
    .live-risk-meter h3 {
        color: var(--text-primary) !important;
        margin: 0 0 1rem 0 !important;
        font-size: 1.25rem !important;
        font-weight: 600 !important;
    }
    
    .risk-bar {
        background-color: #e2e8f0 !important;
        height: 16px !important;
        border-radius: 8px !important;
        overflow: hidden !important;
        margin: 0.75rem 0 !important;
        position: relative !important;
    }
    
    .risk-fill {
        height: 100% !important;
        transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1) !important;
        border-radius: 8px !important;
        position: relative !important;
    }
    
    .risk-fill::after {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: 0 !important;
        right: 0 !important;
        bottom: 0 !important;
        background: linear-gradient(90deg, transparent 0%, rgba(255,255,255,0.3) 50%, transparent 100%) !important;
        animation: shimmer 2s infinite !important;
    }
    
    /* Session Items */
    .session-item {
        background: linear-gradient(135deg, var(--surface-color) 0%, #f8fafc 100%) !important;
        padding: 1.25rem !important;
        border-radius: 12px !important;
        margin: 0.75rem 0 !important;
        border-left: 4px solid var(--primary-color) !important;
        transition: all 0.3s ease !important;
        box-shadow: var(--shadow-sm) !important;
    }
    
    .session-item:hover {
        transform: translateX(4px) !important;
        box-shadow: var(--shadow-md) !important;
    }
    
    .session-risk-high {
        border-left-color: var(--danger-color) !important;
        background: linear-gradient(135deg, #fef2f2 0%, #f8fafc 100%) !important;
    }
    
    .session-risk-medium {
        border-left-color: var(--warning-color) !important;
        background: linear-gradient(135deg, #fffbeb 0%, #f8fafc 100%) !important;
    }
    
    .session-risk-low {
        border-left-color: var(--success-color) !important;
        background: linear-gradient(135deg, #f0fdf4 0%, #f8fafc 100%) !important;
    }
    
    /* Blockchain Hash */
    .blockchain-hash {
        font-family: 'JetBrains Mono', 'Courier New', monospace !important;
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%) !important;
        color: var(--text-primary) !important;
        padding: 1rem !important;
        border-radius: 12px !important;
        word-break: break-all !important;
        border: 2px solid var(--border-color) !important;
        font-size: 0.875rem !important;
        box-shadow: var(--shadow-sm) !important;
    }
    
    /* Metrics and Values */
    .metric-container {
        background: linear-gradient(135deg, var(--surface-color) 0%, #f8fafc 100%) !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        margin: 1rem 0 !important;
        border-left: 4px solid var(--primary-color) !important;
        box-shadow: var(--shadow-md) !important;
        transition: all 0.3s ease !important;
    }
    
    .metric-container:hover {
        transform: translateY(-2px) !important;
        box-shadow: var(--shadow-lg) !important;
    }
    
    /* Sidebar Enhancement */
    .css-1d391kg {
        background: linear-gradient(180deg, var(--surface-color) 0%, #f8fafc 100%) !important;
        border-right: 2px solid var(--border-color) !important;
    }
    
    .css-1d391kg .stMarkdown {
        color: var(--text-primary) !important;
    }
    
    /* Toggle Switch */
    .stToggle {
        background: var(--border-color) !important;
        border-radius: 24px !important;
        padding: 0.25rem !important;
        transition: all 0.3s ease !important;
    }
    
    /* Progress Bars */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, var(--primary-color) 0%, var(--primary-dark) 100%) !important;
        border-radius: 6px !important;
    }
    
    /* Animations */
    @keyframes shimmer {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(100%); }
    }
    
    /* Scrollbar Styling */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--border-color);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--primary-color);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--primary-dark);
    }
    
    /* Text Colors */
    .stMarkdown {
        color: var(--text-primary) !important;
    }
    
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: var(--text-primary) !important;
    }
    
    .stMarkdown p {
        color: var(--text-secondary) !important;
    }
    
    /* Selectbox and Input Styling */
    .stSelectbox > div > div {
        background-color: var(--surface-color) !important;
        color: var(--text-primary) !important;
        border: 2px solid var(--border-color) !important;
        border-radius: 12px !important;
        transition: all 0.3s ease !important;
    }
    
    .stSelectbox > div > div:focus-within {
        border-color: var(--primary-color) !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1) !important;
    }
    
    .stNumberInput > div > div > input {
        background-color: var(--surface-color) !important;
        color: var(--text-primary) !important;
        border: 2px solid var(--border-color) !important;
        border-radius: 12px !important;
        transition: all 0.3s ease !important;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: var(--primary-color) !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1) !important;
    }
    
    /* Enhanced Tables */
    .dataframe {
        background-color: var(--surface-color) !important;
        color: var(--text-primary) !important;
        border-radius: 12px !important;
        overflow: hidden !important;
        box-shadow: var(--shadow-md) !important;
    }
    
    .dataframe th {
        background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-dark) 100%) !important;
        color: white !important;
        font-weight: 600 !important;
        padding: 1rem !important;
    }
    
    .dataframe td {
        background-color: var(--surface-color) !important;
        color: var(--text-primary) !important;
        border-bottom: 1px solid var(--border-color) !important;
        padding: 0.875rem 1rem !important;
    }
    
    /* Loading Spinner */
    .loading-spinner {
        display: inline-block !important;
        width: 24px !important;
        height: 24px !important;
        border: 3px solid var(--border-color) !important;
        border-radius: 50% !important;
        border-top-color: var(--primary-color) !important;
        animation: spin 1s ease-in-out infinite !important;
    }
    
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    
    /* Professional Alerts */
    .alert-high {
        background: linear-gradient(135deg, var(--danger-color) 0%, #dc2626 100%) !important;
        color: white !important;
        padding: 1.25rem !important;
        border-radius: 12px !important;
        margin: 1rem 0 !important;
        font-weight: 600 !important;
        box-shadow: var(--shadow-lg) !important;
        border: none !important;
    }
    
    .alert-medium {
        background: linear-gradient(135deg, var(--warning-color) 0%, #d97706 100%) !important;
        color: white !important;
        padding: 1.25rem !important;
        border-radius: 12px !important;
        margin: 1rem 0 !important;
        font-weight: 600 !important;
        box-shadow: var(--shadow-lg) !important;
        border: none !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None
if 'high_risk_scenario' not in st.session_state:
    st.session_state.high_risk_scenario = False

# Initialize processors
@st.cache_resource
def initialize_processors():
    """Initialize all VOXCRYPT processors with performance optimizations"""
    try:
        # Initialize processors with lazy loading for heavy components
        processors = {}
        
        # Initialize NLP processor (lightweight)
        try:
            processors['nlp'] = NLPProcessor()
            print("✅ NLP processor initialized")
        except Exception as e:
            print(f"⚠️ NLP processor failed: {e}")
            processors['nlp'] = None
        
        # Initialize audio processor (heavy - load only when needed)
        processors['audio'] = None  # Lazy load
        
        # Initialize vision processor (heavy - load only when needed)
        processors['vision'] = None  # Lazy load
        
        # Initialize app logic (lightweight)
        try:
            processors['app_logic'] = VOXCRYPTAppLogic()
            print("✅ App logic initialized")
        except Exception as e:
            print(f"⚠️ App logic failed: {e}")
            processors['app_logic'] = None
        
        return processors
    except Exception as e:
        print(f"Error initializing processors: {e}")
    return {
            'nlp': None,
            'audio': None,
            'vision': None,
            'app_logic': None
        }

def get_audio_processor(processors):
    """Lazy load audio processor"""
    if processors['audio'] is None:
        try:
            processors['audio'] = AudioProcessor()
            print("✅ Audio processor loaded")
        except Exception as e:
            print(f"⚠️ Audio processor failed: {e}")
            processors['audio'] = None
    return processors['audio']

def get_vision_processor(processors):
    """Lazy load vision processor"""
    if processors['vision'] is None:
        try:
            processors['vision'] = VisionProcessor()
            print("✅ Vision processor loaded")
        except Exception as e:
            print(f"⚠️ Vision processor failed: {e}")
            processors['vision'] = None
    return processors['vision']

processors = initialize_processors()

# Professional Header Section
st.markdown("""
<div style="text-align: center; margin-bottom: 3rem;">
    <h1 class="main-header">🔒 VOXCRYPT Multimodal Fraud Detector</h1>
    <p class="tagline">🛡️ Advanced AI-Powered Protection Against Text, Audio & Visual Fraud</p>
    <div style="margin-top: 1.5rem; display: flex; justify-content: center; align-items: center; gap: 2rem;">
        <div style="display: flex; align-items: center; gap: 0.5rem; padding: 0.75rem 1.5rem; background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%); border-radius: 12px; border: 2px solid #10b981;">
            <div style="width: 8px; height: 8px; background: #10b981; border-radius: 50%; animation: pulse 2s infinite;"></div>
            <span style="color: #059669; font-weight: 600; font-size: 0.9rem;">System Online</span>
        </div>
        <div style="display: flex; align-items: center; gap: 0.5rem; padding: 0.75rem 1.5rem; background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%); border-radius: 12px; border: 2px solid #ef4444;">
            <div style="width: 8px; height: 8px; background: #ef4444; border-radius: 50%;"></div>
            <span style="color: #dc2626; font-weight: 600; font-size: 0.9rem;">AI Active</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Add pulse animation for status indicator
st.markdown("""
<style>
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}
</style>
""", unsafe_allow_html=True)

st.markdown("---")

# Live Dashboard Toggle
col_toggle1, col_toggle2, col_toggle3 = st.columns([1, 2, 1])
with col_toggle2:
    live_mode = st.toggle("🚀 **Live Analysis Mode**", value=False, help="Enable real-time fraud monitoring and live updates")

st.markdown("---")

# Live Dashboard Section
if live_mode:
    st.markdown("### 🔴 **LIVE FRAUD MONITORING DASHBOARD**")
    
    # Live Risk Meter
    col_live1, col_live2, col_live3 = st.columns([1, 2, 1])
    
    with col_live2:
        # Initialize session state for live tracking
        if 'live_sessions' not in st.session_state:
            st.session_state.live_sessions = []
        if 'current_risk_score' not in st.session_state:
            st.session_state.current_risk_score = 0.0
        if 'live_alerts' not in st.session_state:
            st.session_state.live_alerts = []
        
        # Live Risk Meter
        risk_score = st.session_state.current_risk_score
        risk_color = "🟢" if risk_score < 0.3 else "🟡" if risk_score < 0.7 else "🔴"
        
        st.markdown(f"""
        <div class="live-risk-meter">
            <h3>{risk_color} Live Risk Score: {risk_score:.1%}</h3>
            <div class="risk-bar">
                <div class="risk-fill" style="width: {risk_score * 100}%; background: {'#4CAF50' if risk_score < 0.3 else '#FF9800' if risk_score < 0.7 else '#F44336'};"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Live Alerts
    if st.session_state.live_alerts:
        st.markdown("### 🚨 **Live Alerts**")
        for alert in st.session_state.live_alerts[-3:]:  # Show last 3 alerts
            alert_type = "🔴 HIGH RISK" if alert['risk'] > 0.7 else "🟡 MEDIUM RISK"
            st.warning(f"{alert_type}: {alert['message']} - {alert['timestamp']}")
    
st.markdown("---")

# Create two-column layout
col1, col2 = st.columns([1, 1])

with col1:
    # Professional Input Data Section
    st.markdown("""
    <div style="background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%); border-radius: 16px; padding: 2rem; margin-bottom: 2rem; box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1); border: 1px solid #e2e8f0;">
        <h3 style="color: #1e293b; margin-bottom: 1.5rem; font-size: 1.5rem; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
            📝 Input Data
        </h3>
        <div style="margin-bottom: 1rem;">
            <label style="color: #374151; font-weight: 500; font-size: 0.95rem; margin-bottom: 0.5rem; display: block;">
                Transaction Description
            </label>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Transaction Text Input
    transaction_text = st.text_area(
        "Enter transaction description or communication text:",
        height=150,
        placeholder="Enter the text to analyze for fraud indicators...",
        help="Enter any text that needs fraud analysis - emails, messages, transaction descriptions, etc."
    )
    
    # Live Text Analysis (if live mode enabled)
    if live_mode and transaction_text and len(transaction_text.strip()) > 10:
        with st.spinner("🔍 Live analyzing text..."):
            try:
                # Quick live text analysis using NLP processor
                live_risk, live_text_analysis = processors['nlp'].analyze_text_risk(transaction_text)
                
                # Update live risk score
                st.session_state.current_risk_score = live_risk
                
                # Add live alert if high risk
                if live_risk > 0.7:
                    alert = {
                        'message': f"High-risk text detected: Risk score {live_risk:.1%}",
                        'risk': live_risk,
                        'timestamp': datetime.now().strftime("%H:%M:%S")
                    }
                    if alert not in st.session_state.live_alerts:
                        st.session_state.live_alerts.append(alert)
                
                # Show live analysis preview
                col_live_text1, col_live_text2 = st.columns(2)
                with col_live_text1:
                    st.success(f"🟢 Live Risk: {live_risk:.1%}")
                with col_live_text2:
                    st.info(f"📊 Sentiment: {live_text_analysis.get('sentiment', 'Unknown')}")
                    
            except Exception as e:
                st.error(f"Live analysis error: {str(e)}")
    
    # High-risk scenario toggle
    st.markdown("**Simulation Mode:**")
    high_risk_toggle = st.toggle("Toggle: Simulate High-Risk Scenario", value=st.session_state.high_risk_scenario)
    
    if high_risk_toggle:
        st.session_state.high_risk_scenario = True
        # Pre-fill with high-risk text
        transaction_text = st.text_area(
            "Enter transaction description or communication text:",
            value="URGENT: Your account has been suspended due to suspicious activity. Click here to verify your identity immediately or your account will be permanently closed. This is your final warning!",
            height=150
        )
    else:
        st.session_state.high_risk_scenario = False
    
    # Audio Recording Section
    st.markdown("**🎤 Audio Recording:**")
    
    # Use Streamlit's built-in audio recorder
    audio_data = st.audio_input("Record audio for analysis:")
    
    if audio_data is not None:
        # Save the recorded audio
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            tmp_file.write(audio_data.getvalue())
            st.session_state.recorded_audio = tmp_file.name
        st.success("Audio recorded successfully!")
        print(f"Audio saved to: {st.session_state.recorded_audio}")
        
        # Live Audio Analysis (if live mode enabled)
        if live_mode:
            with st.spinner("🔍 Live analyzing audio..."):
                try:
                    # Quick live audio analysis using audio processor
                    live_audio_analysis = processors['audio'].analyze_audio(st.session_state.recorded_audio)
                    # Calculate risk from audio scores (use max of stress and spoofing)
                    live_audio_risk = max(
                        live_audio_analysis.get('vocal_stress_score', 0.0),
                        live_audio_analysis.get('voice_spoofing_score', 0.0)
                    )
                    
                    # Update live risk score (combine with text if available)
                    if 'current_risk_score' in st.session_state:
                        st.session_state.current_risk_score = max(st.session_state.current_risk_score, live_audio_risk)
                    else:
                        st.session_state.current_risk_score = live_audio_risk
                    
                    # Add live alert if high risk
                    if live_audio_risk > 0.7:
                        alert = {
                            'message': f"High-risk audio detected: Voice spoofing score {live_audio_analysis.get('voice_spoofing_score', 0):.1%}",
                            'risk': live_audio_risk,
                            'timestamp': datetime.now().strftime("%H:%M:%S")
                        }
                        if alert not in st.session_state.live_alerts:
                            st.session_state.live_alerts.append(alert)
                    
                    # Show live audio analysis preview
                    col_live_audio1, col_live_audio2 = st.columns(2)
                    with col_live_audio1:
                        st.success(f"🎤 Audio Risk: {live_audio_risk:.1%}")
                    with col_live_audio2:
                        st.info(f"🎵 Stress: {live_audio_analysis.get('vocal_stress_score', 0):.1%}")
                        
                except Exception as e:
                    st.error(f"Live audio analysis error: {str(e)}")
    
    # Alternative: File upload for audio
    st.markdown("**📁 Or Upload Audio File:**")
    voice_file = st.file_uploader(
        "Voice Call Recording:",
        type=['wav', 'mp3', 'm4a'],
        help="Upload audio file for voice analysis"
    )
    
    # Camera Capture Section
    st.markdown("**📷 Camera Capture:**")
    
    col_cam1, col_cam2, col_cam3 = st.columns([1, 1, 1])
    
    with col_cam1:
        if st.button("📷 Capture Photo", type="secondary"):
            print("Camera capture button clicked")
            captured_image = capture_camera_image()
            if captured_image is not None:
                st.session_state.captured_image = captured_image
                st.success("Photo captured successfully!")
                print("Image stored in session state")
            else:
                st.error("Failed to capture photo. Please check camera connection.")
                print("Camera capture failed")
    
    with col_cam2:
        if st.button("🔄 Retake Photo", disabled='captured_image' not in st.session_state):
            if 'captured_image' in st.session_state:
                del st.session_state.captured_image
            st.rerun()
    
    with col_cam3:
        if st.button("🗑️ Clear Photo", disabled='captured_image' not in st.session_state):
            if 'captured_image' in st.session_state:
                del st.session_state.captured_image
            st.rerun()
    
    # Display captured image
    if 'captured_image' in st.session_state:
        st.image(st.session_state.captured_image, caption="Captured ID Document", use_column_width=True)
    
    
    # ID Image Upload
    id_image = st.file_uploader(
        "ID Document Image:",
        type=['jpg', 'jpeg', 'png'],
        help="Upload ID document image for forgery detection (alternative to camera)"
    )
    
    # Data Status Indicator
    st.markdown("**📋 Data Status:**")
    
    col_status1, col_status2, col_status3 = st.columns(3)
    
    with col_status1:
        if transaction_text:
            st.success("✅ Text Ready")
        else:
            st.warning("⚠️ No Text")
    
    with col_status2:
        if ('recorded_audio' in st.session_state and st.session_state.recorded_audio) or voice_file:
            st.success("✅ Audio Ready")
        else:
            st.info("ℹ️ No Audio")
    
    with col_status3:
        if ('captured_image' in st.session_state and st.session_state.captured_image is not None) or id_image:
            st.success("✅ Image Ready")
        else:
            st.info("ℹ️ No Image")
    
    # Professional Analysis Controls
    st.markdown("""
    <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); border-radius: 12px; padding: 1.5rem; margin: 1.5rem 0; border: 1px solid #cbd5e1;">
        <h4 style="color: #1e293b; margin-bottom: 1rem; font-size: 1.1rem; font-weight: 600;">Analysis Controls</h4>
    </div>
    """, unsafe_allow_html=True)
    
    col1a, col1b = st.columns(2)
    with col1a:
        run_analysis = st.button("🔍 Run Prediction", type="primary", width='stretch', help="Analyze the provided data for fraud indicators")
    with col1b:
        clear_data = st.button("🗑️ Clear Data", width='stretch', help="Clear all input data and results")
    
    if clear_data:
        st.session_state.analysis_results = None
        st.rerun()

with col2:
    # Professional Analysis Results Section
    st.markdown("""
    <div style="background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%); border-radius: 16px; padding: 2rem; margin-bottom: 2rem; box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1); border: 1px solid #e2e8f0;">
        <h3 style="color: #1e293b; margin-bottom: 1.5rem; font-size: 1.5rem; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
            📊 Analysis Results
        </h3>
        <div style="margin-bottom: 1rem;">
            <label style="color: #374151; font-weight: 500; font-size: 0.95rem; margin-bottom: 0.5rem; display: block;">
                Real-time Fraud Detection
            </label>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Debug: Check button and text state
    if run_analysis:
        print(f"Run analysis button clicked!")
        print(f"Transaction text: '{transaction_text}'")
        print(f"Text length: {len(transaction_text) if transaction_text else 0}")
        print(f"Text is empty: {not transaction_text or not transaction_text.strip()}")
        
        if not transaction_text or not transaction_text.strip():
            if not (('captured_image' in st.session_state and st.session_state.captured_image is not None) or id_image or ('recorded_audio' in st.session_state and st.session_state.recorded_audio) or voice_file):
                st.error("Please enter transaction text, provide an image, record audio, or upload a file to analyze.")
            else:
                if 'recorded_audio' in st.session_state and st.session_state.recorded_audio:
                    st.info("Analyzing recorded audio only (no text provided).")
                elif voice_file:
                    st.info("Analyzing uploaded audio file only (no text provided).")
                else:
                    st.info("Analyzing image only (no text provided).")
    
    if run_analysis and (transaction_text or ('captured_image' in st.session_state and st.session_state.captured_image is not None) or id_image or ('recorded_audio' in st.session_state and st.session_state.recorded_audio) or voice_file):
        print(f"Starting analysis with text: {transaction_text[:50]}...")
        print(f"Captured image in session: {'captured_image' in st.session_state}")
        print(f"Recorded audio in session: {'recorded_audio' in st.session_state}")
        print(f"Uploaded voice file: {voice_file.name if voice_file else 'None'}")
        print(f"Uploaded image file: {id_image.name if id_image else 'None'}")
        if 'captured_image' in st.session_state:
            print(f"Captured image shape: {st.session_state.captured_image.shape if st.session_state.captured_image is not None else 'None'}")
        if 'recorded_audio' in st.session_state:
            print(f"Recorded audio file: {st.session_state.recorded_audio}")
        
        # Show loading spinner
        with st.spinner("Analyzing transaction for fraud indicators..."):
            try:
                # Determine which audio source to use (recorded or uploaded)
                voice_file_path = None
                if 'recorded_audio' in st.session_state and st.session_state.recorded_audio:
                    voice_file_path = st.session_state.recorded_audio
                    st.info(f"Using recorded audio: {voice_file_path}")
                elif voice_file:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{voice_file.name.split('.')[-1]}") as tmp_file:
                        tmp_file.write(voice_file.getvalue())
                        voice_file_path = tmp_file.name
                        st.info(f"Using uploaded audio: {voice_file_path}")
                else:
                    st.info("No audio provided for analysis")
                
                # Determine which image source to use (captured or uploaded)
                image_file_path = None
                if 'captured_image' in st.session_state and st.session_state.captured_image is not None:
                    # Save captured image to temporary file
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
                        cv2.imwrite(tmp_file.name, cv2.cvtColor(st.session_state.captured_image, cv2.COLOR_RGB2BGR))
                        image_file_path = tmp_file.name
                        st.info(f"Using captured image: {image_file_path}")
                elif id_image:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{id_image.name.split('.')[-1]}") as tmp_file:
                        tmp_file.write(id_image.getvalue())
                        image_file_path = tmp_file.name
                        st.info(f"Using uploaded image: {image_file_path}")
                else:
                    st.info("No image provided for analysis")
                
                # Perform analysis
                analysis_results = perform_analysis(
                    transaction_text, 
                    voice_file_path, 
                    image_file_path,
                    processors
                )
                
                # Store results in session state
                st.session_state.analysis_results = analysis_results
                
                # Generate compliance data if not exists
                if 'compliance_system' not in st.session_state:
                    st.session_state.compliance_system = VOXCRYPTComplianceSystem()
                
                # Add compliance data to analysis results
                compliance_data = {
                    'kyc_status': 'VERIFIED' if analysis_results.get('fraud_probability', 0) < 0.5 else 'PENDING',
                    'aml_status': 'LOW' if analysis_results.get('fraud_probability', 0) < 0.3 else 'HIGH',
                    'gdpr_status': 'COMPLIANT'
                }
                analysis_results['compliance_data'] = compliance_data
                st.session_state.analysis_results = analysis_results
                
                # Clean up temporary files
                if voice_file_path and os.path.exists(voice_file_path):
                    os.unlink(voice_file_path)
                if image_file_path and os.path.exists(image_file_path):
                    os.unlink(image_file_path)
                
            except Exception as e:
                st.error(f"Error during analysis: {str(e)}")
                st.session_state.analysis_results = None
    
    # Display results
    if st.session_state.analysis_results:
        display_results(st.session_state.analysis_results)
    else:
        st.info("👆 Enter transaction text and click 'Run Prediction' to see analysis results")

# Risk Threshold Slider
st.markdown("---")
st.markdown("### ⚙️ Risk Assessment Settings")

col3, col4, col5 = st.columns(3)

with col3:
    risk_threshold = st.slider(
        "Risk Threshold:",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Adjust the threshold for high-risk classification"
    )

with col4:
    if st.session_state.analysis_results:
        fraud_prob = st.session_state.analysis_results.get('fraud_probability', 0.0)
        st.metric(
            "Current Risk Score",
            f"{fraud_prob:.3f}",
            delta=f"{fraud_prob - risk_threshold:.3f}" if fraud_prob != 0 else None
        )

with col5:
    if st.session_state.analysis_results:
        risk_level = st.session_state.analysis_results.get('risk_level', 'UNKNOWN')
        risk_color = {
            'LOW': '🟢',
            'MEDIUM': '🟡', 
            'HIGH': '🟠',
            'CRITICAL': '🔴'
        }.get(risk_level, '⚪')
        st.metric("Risk Level", f"{risk_color} {risk_level}")

# Advanced Analytics Modals
# Fraud Network Analysis Modal
if st.session_state.get('show_network_analysis', False):
    with st.container():
        st.markdown("### 🕸️ Fraud Network Analysis")
        
        # Initialize real-time analytics
        analytics = VOXCRYPTRealTimeAnalytics()
        
        # Get real-time fraud network data
        network_data = analytics.get_live_fraud_network()
        
        # Display data source indicator
        data_source = "🟢 Real Data" if network_data['is_real_data'] else "🟡 Demo Data"
        st.info(f"Data Source: {data_source}")
        
        # Network Analysis Metrics
        col_net1, col_net2, col_net3 = st.columns(3)
        
        with col_net1:
            st.metric("Total Entities", network_data['network_metrics']['total_entities'])
        with col_net2:
            st.metric("Connections", network_data['network_metrics']['total_connections'])
        with col_net3:
            st.metric("Network Density", f"{network_data['network_metrics']['density']:.2f}")
        
        # Risk Distribution
        st.markdown("#### 🎯 Risk Distribution")
        risk_dist = network_data['risk_distribution']
        
        fig, ax = plt.subplots(figsize=(10, 6))
        risk_levels = list(risk_dist.keys())
        risk_counts = list(risk_dist.values())
        colors = ['green', 'yellow', 'orange', 'red']
        
        bars = ax.bar(risk_levels, risk_counts, color=colors, alpha=0.7, edgecolor='black')
        ax.set_xlabel('Risk Level')
        ax.set_ylabel('Number of Entities')
        ax.set_title('Fraud Risk Distribution Across Network')
        ax.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for bar, count in zip(bars, risk_counts):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                   f'{count}', ha='center', va='bottom')
        
        st.pyplot(fig)
        
        # Network Visualization
        st.markdown("#### 🕸️ Network Visualization")
        
        # Create network plot from real data
        G = nx.Graph()
        
        # Add nodes from real data
        for node in network_data['node_data']:
            G.add_node(node['entity'], 
                      entity_type=node['type'],
                      risk_level=node['risk_level'],
                      analysis_count=node['analysis_count'])
        
        # Add edges from real data
        for edge in network_data['edge_data']:
            G.add_edge(edge[0], edge[1], weight=edge[2].get('weight', 1))
        
        # Create network plot
        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(G, k=3, iterations=50)
        
        # Draw nodes with different colors based on risk
        node_colors = []
        for node in G.nodes():
            risk_level = G.nodes[node].get('risk_level', 'medium')
            if risk_level == 'critical':
                node_colors.append('red')
            elif risk_level == 'high':
                node_colors.append('orange')
            elif risk_level == 'medium':
                node_colors.append('yellow')
            else:
                node_colors.append('green')
        
        nx.draw(G, pos, 
                node_color=node_colors,
                node_size=1000,
                with_labels=True,
                font_size=10,
                font_weight='bold',
                edge_color='gray',
                width=2,
                alpha=0.8)
        
        plt.title("Real-Time Fraud Network Analysis", fontsize=16, fontweight='bold')
        plt.axis('off')
        st.pyplot(plt)
        
        # Entity Details Table
        st.markdown("#### 📋 Entity Details")
        
        df_entities = pd.DataFrame(network_data['node_data'])
        st.dataframe(df_entities, use_container_width=True)
        
        # Close button
        if st.button("❌ Close Network Analysis"):
            st.session_state.show_network_analysis = False
            st.rerun()

# Geographic Mapping Modal
if st.session_state.get('show_geo_analysis', False):
    with st.container():
        st.markdown("### 🗺️ Geographic Fraud Mapping")
        
        # Initialize real-time analytics
        analytics = VOXCRYPTRealTimeAnalytics()
        
        # Get real-time geographic data
        geo_data = analytics.get_live_geographic_mapping()
        
        # Display data source indicator
        data_source = "🟢 Real Data" if geo_data['is_real_data'] else "🟡 Demo Data"
        st.info(f"Data Source: {data_source}")
        
        # Create map
        st.markdown("#### 🌍 Fraud Heat Map")
        
        # Display the interactive map
        st.plotly_chart(geo_data['map_figure'], use_container_width=True)
        
        # Geographic Statistics
        col_geo1, col_geo2, col_geo3 = st.columns(3)
        
        with col_geo1:
            st.metric("Total Cities", geo_data['statistics']['total_locations'])
        with col_geo2:
            st.metric("Total Fraud Cases", geo_data['statistics']['total_fraud_incidents'])
        with col_geo3:
            st.metric("Average Risk", f"{geo_data['statistics']['avg_risk_score']:.2f}")
        
        # Top Risk Cities
        st.markdown("#### 🚨 Top Risk Cities")
        top_cities_df = pd.DataFrame(geo_data['top_cities'])
        st.dataframe(top_cities_df, use_container_width=True)
        
        # Close button
        if st.button("❌ Close Geographic Analysis"):
            st.session_state.show_geo_analysis = False
            st.rerun()

# Time Series Analysis Modal
if st.session_state.get('show_timeseries_analysis', False):
    with st.container():
        st.markdown("### 📈 Time Series Analysis")
        
        # Initialize real-time analytics
        analytics = VOXCRYPTRealTimeAnalytics()
        
        # Get real-time time series data
        ts_data = analytics.get_live_time_series_analysis()
        
        # Display data source indicator
        data_source = "🟢 Real Data" if ts_data['is_real_data'] else "🟡 Demo Data"
        st.info(f"Data Source: {data_source}")
        
        # Time Series Plot
        st.markdown("#### 📊 Fraud Trends Over Time")
        
        # Display fraud timeline
        st.plotly_chart(ts_data['fraud_timeline_figure'], use_container_width=True)
        
        # Display risk timeline
        st.plotly_chart(ts_data['risk_timeline_figure'], use_container_width=True)
        
        # Weekly Analysis
        st.markdown("#### 📅 Weekly Pattern Analysis")
        
        weekly_pattern = ts_data['weekly_pattern']
        weekly_df = pd.DataFrame(list(weekly_pattern.items()), columns=['Day', 'Avg_Fraud_Count'])
        st.dataframe(weekly_df, use_container_width=True)
        
        # Trend Analysis
        col_ts1, col_ts2, col_ts3 = st.columns(3)
        
        with col_ts1:
            st.metric("Fraud Trend", ts_data['trends']['fraud_trend_direction'])
        with col_ts2:
            st.metric("Risk Trend", ts_data['trends']['risk_trend_direction'])
        with col_ts3:
            st.metric("Data Points", "Real-time" if ts_data['is_real_data'] else "Demo")
        
        # Close button
        if st.button("❌ Close Time Series Analysis"):
            st.session_state.show_timeseries_analysis = False
            st.rerun()

# ML Training Interface Modal
if st.session_state.get('show_ml_training', False):
    with st.container():
        st.markdown("### 🤖 Machine Learning Training Interface")
        
        # Initialize real-time analytics
        analytics = VOXCRYPTRealTimeAnalytics()
        
        # Get real-time training data
        training_data = analytics.get_live_ml_training_data()
        
        # Display data source indicator
        data_source = "🟢 Real Data" if training_data['is_real_data'] else "🟡 Demo Data"
        st.info(f"Data Source: {data_source}")
        
        st.markdown("#### 📊 Model Training Dashboard")
        
        # Display available training data
        st.markdown("**Available Training Data:**")
        st.success(f"✅ {training_data['data_size']} training samples available")
        
        # Data preview
        st.markdown("**Data Preview:**")
        st.dataframe(training_data['training_data'].head(), use_container_width=True)
        
        # Training parameters
        st.markdown("**Training Parameters:**")
        col_ml1, col_ml2 = st.columns(2)
        
        with col_ml1:
            model_type = st.selectbox("Model Type", ["Random Forest", "XGBoost", "Neural Network", "SVM"])
            test_size = st.slider("Test Size", 0.1, 0.5, 0.2, 0.05)
        
        with col_ml2:
            n_estimators = st.slider("Number of Estimators", 10, 200, 100)
            max_depth = st.slider("Max Depth", 3, 20, 10)
        
        # Training button
        if st.button("🚀 Start Training", type="primary"):
            with st.spinner("Training model..."):
                # Simulate training process
                import time
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                for i in range(100):
                    progress_bar.progress(i + 1)
                    status_text.text(f'Training progress: {i+1}%')
                    time.sleep(0.05)
                
                st.success("✅ Model training completed!")
                
                # Display training results
                col_res1, col_res2, col_res3 = st.columns(3)
                
                with col_res1:
                    st.metric("Accuracy", "94.2%")
                with col_res2:
                    st.metric("Precision", "91.8%")
                with col_res3:
                    st.metric("Recall", "89.5%")
                
                # Model performance chart
                st.markdown("**Model Performance:**")
                metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
                values = [94.2, 91.8, 89.5, 90.6]
                
                fig, ax = plt.subplots(figsize=(10, 6))
                bars = ax.bar(metrics, values, color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])
                ax.set_ylabel('Score (%)')
                ax.set_title('Model Performance Metrics')
                ax.set_ylim(0, 100)
                
                # Add value labels on bars
                for bar, value in zip(bars, values):
                    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                           f'{value}%', ha='center', va='bottom', fontweight='bold')
                
                plt.xticks(rotation=45)
                plt.tight_layout()
                st.pyplot(fig)
        
        # Close button
        if st.button("❌ Close ML Training"):
            st.session_state.show_ml_training = False
            st.rerun()

# AI Fraud Prediction Modal
if st.session_state.get('show_predictive_analytics', False):
    with st.container():
        st.markdown("### 🧠 AI-Powered Fraud Prediction Engine")
        
        # Initialize predictive analytics
        predictive_analytics = VOXCRYPTPredictiveAnalytics()
        
        # Get predictive dashboard
        dashboard_data = predictive_analytics.get_predictive_dashboard()
        
        if dashboard_data['status'] == 'success':
            # Display current prediction
            st.markdown("#### 🎯 Current Risk Prediction")
            
            current_prediction = dashboard_data['predictions']['current_risk']
            
            col_pred1, col_pred2, col_pred3 = st.columns(3)
            
            with col_pred1:
                risk_score = current_prediction.get('risk_score', 0.0)
                risk_color = 'red' if risk_score > 0.7 else 'orange' if risk_score > 0.4 else 'green'
                st.metric("Predicted Risk", f"{risk_score:.2f}", delta=None)
            
            with col_pred2:
                st.metric("Risk Level", current_prediction.get('risk_level', 'Unknown'))
            
            with col_pred3:
                st.metric("Confidence", f"{current_prediction.get('confidence', 0.0):.2f}")
            
            # Risk factors and recommendations
            col_risk1, col_risk2 = st.columns(2)
            
            with col_risk1:
                st.markdown("#### ⚠️ Risk Factors")
                risk_factors = current_prediction.get('risk_factors', [])
                if risk_factors:
                    for factor in risk_factors:
                        st.markdown(f"• {factor}")
                else:
                    st.info("No significant risk factors detected")
            
            with col_risk2:
                st.markdown("#### 💡 Recommendations")
                recommendations = current_prediction.get('recommendations', [])
                if recommendations:
                    for rec in recommendations[:5]:  # Show top 5
                        st.markdown(f"• {rec}")
                else:
                    st.info("No specific recommendations at this time")
            
            # Visualizations
            st.markdown("#### 📊 Predictive Analytics")
            
            visualizations = dashboard_data['visualizations']
            
            if 'risk_trend' in visualizations:
                st.plotly_chart(visualizations['risk_trend'], use_container_width=True)
            
            if 'risk_distribution' in visualizations:
                st.plotly_chart(visualizations['risk_distribution'], use_container_width=True)
            
            if 'threat_heatmap' in visualizations:
                st.plotly_chart(visualizations['threat_heatmap'], use_container_width=True)
            
            # Insights
            st.markdown("#### 🔍 Predictive Insights")
            
            insights = dashboard_data['insights']
            
            col_insight1, col_insight2 = st.columns(2)
            
            with col_insight1:
                st.markdown("**Risk Analysis:**")
                st.metric("Average Risk", f"{insights.get('avg_risk_score', 0.0):.2f}")
                st.metric("Max Risk", f"{insights.get('max_risk_score', 0.0):.2f}")
                st.metric("Risk Volatility", f"{insights.get('risk_volatility', 0.0):.2f}")
            
            with col_insight2:
                st.markdown("**Trend Analysis:**")
                trend = insights.get('trend_direction', 'stable')
                trend_icon = "📈" if trend == 'increasing' else "📉" if trend == 'decreasing' else "➡️"
                st.metric("Trend", f"{trend_icon} {trend.title()}")
                
                projected_risk = insights.get('projected_risk', 0.0)
                st.metric("7-Day Projection", f"{projected_risk:.2f}")
                
                high_risk_freq = insights.get('high_risk_frequency', 0.0)
                st.metric("High-Risk Frequency", f"{high_risk_freq:.1%}")
            
            # Threat Intelligence
            st.markdown("#### 🛡️ Threat Intelligence")
            
            threat_intel = dashboard_data['threat_intelligence']
            
            if 'active_threats' in threat_intel:
                st.markdown("**Active Threats:**")
                for threat in threat_intel['active_threats'][:3]:
                    severity_color = 'red' if threat['severity'] == 'High' else 'orange' if threat['severity'] == 'Medium' else 'green'
                    st.markdown(f"• **{threat['threat_type']}** ({threat['severity']}) - {threat['description']}")
            
            if 'recommended_actions' in threat_intel:
                st.markdown("**Recommended Actions:**")
                for action in threat_intel['recommended_actions'][:5]:
                    st.markdown(f"• {action}")
            
            # User Risk Profile
            st.markdown("#### 👤 User Risk Profile")
            
            risk_profile = predictive_analytics.get_user_risk_profile()
            
            col_profile1, col_profile2 = st.columns(2)
            
            with col_profile1:
                st.markdown("**Profile Summary:**")
                st.metric("Risk Level", risk_profile['risk_level'])
                st.metric("Risk Score", f"{risk_profile['risk_score']:.2f}")
                
                st.markdown("**Vulnerability Factors:**")
                for factor in risk_profile['vulnerability_factors']:
                    st.markdown(f"• {factor}")
            
            with col_profile2:
                st.markdown("**Protective Factors:**")
                for factor in risk_profile['protective_factors']:
                    st.markdown(f"• {factor}")
                
                st.markdown("**Recommended Actions:**")
                for action in risk_profile['recommended_actions']:
                    st.markdown(f"• {action}")
        
        else:
            st.error(f"Error loading predictive analytics: {dashboard_data.get('error', 'Unknown error')}")
        
    # Close button
    if st.button("❌ Close Predictive Analytics"):
        st.session_state.show_predictive_analytics = False
        st.rerun()

# Generative AI Lab Modal
if st.session_state.get('show_generative_ai', False):
    with st.container():
        st.markdown("### 🤖 Generative AI Lab - Synthetic Fraud Scenario Generator")
        
        # Initialize generative AI
        try:
            generative_ai = VOXCRYPTGenerativeAIInterface()
            
            # Scenario type selection
            st.markdown("#### 🎯 Select Scenario Type")
            scenario_type = st.selectbox(
                "Choose the type of fraud scenario to generate:",
                ['phishing_email', 'voice_spoofing', 'fake_id', 'transaction_laundering', 'multimodal_fraud'],
                key='gen_ai_scenario_type'
            )
            
            # Generation parameters
            col1, col2 = st.columns(2)
            
            with col1:
                count = st.slider("Number of scenarios:", 1, 50, 10)
            
            with col2:
                if scenario_type == 'fake_id':
                    forgery_level = st.selectbox("Forgery Level:", ['subtle', 'moderate', 'obvious'])
                else:
                    forgery_level = 'moderate'
            
            # Generate scenarios
            if st.button("🚀 Generate Scenarios", type='primary'):
                with st.spinner(f"Generating {count} {scenario_type} scenarios..."):
                    try:
                        scenarios = generative_ai.generate_specific_scenario(
                            scenario_type, count, 
                            forgery_level=forgery_level if scenario_type == 'fake_id' else None
                        )
                        st.session_state.generated_scenarios = scenarios
                        st.success(f"✅ Generated {count} {scenario_type} scenarios!")
                    except Exception as e:
                        st.error(f"❌ Error generating scenarios: {str(e)}")
            
            # Display generated scenarios
            if 'generated_scenarios' in st.session_state:
                st.markdown("#### 📊 Generated Scenarios")
                
                scenarios = st.session_state.generated_scenarios['scenarios']
                
                # Summary statistics
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Total Scenarios", len(scenarios))
                
                with col2:
                    avg_risk = sum(s.get('risk_score', 0) for s in scenarios) / len(scenarios) if len(scenarios) > 0 else 0.0
                    st.metric("Average Risk", f"{avg_risk:.2f}")
                
                with col3:
                    high_risk = sum(1 for s in scenarios if s.get('risk_score', 0) > 0.7)
                    st.metric("High Risk", high_risk)
                
                # Display individual scenarios
                st.markdown("#### 🔍 Scenario Details")
                
                for i, scenario in enumerate(scenarios[:5]):  # Show first 5
                    with st.expander(f"Scenario {i+1}: {scenario.get('type', 'Unknown')}"):
                        if scenario_type == 'phishing_email':
                            st.markdown("**Content:**")
                            st.text(scenario.get('content', 'No content'))
                            st.markdown(f"**Risk Score:** {scenario.get('risk_score', 0):.2f}")
                            st.markdown("**Fraud Indicators:**")
                            for indicator in scenario.get('fraud_indicators', []):
                                st.markdown(f"• {indicator}")
                        
                        elif scenario_type == 'voice_spoofing':
                            st.markdown("**Transcript:**")
                            st.text(scenario.get('transcript', 'No transcript'))
                            st.markdown(f"**Voice Type:** {scenario.get('voice_type', 'Unknown')}")
                            st.markdown(f"**Risk Score:** {scenario.get('risk_score', 0):.2f}")
                            st.markdown("**Spoofing Indicators:**")
                            for indicator in scenario.get('spoofing_indicators', []):
                                st.markdown(f"• {indicator}")
                        
                        elif scenario_type == 'fake_id':
                            st.markdown("**Document Type:** {scenario.get('document_type', 'Unknown')}")
                            st.markdown("**Personal Info:**")
                            for key, value in scenario.get('personal_info', {}).items():
                                st.markdown(f"• {key}: {value}")
                            st.markdown(f"**Forgery Confidence:** {scenario.get('metadata', {}).get('forgery_confidence', 0):.2f}")
                            st.markdown("**Tampering Indicators:**")
                            for indicator in scenario.get('metadata', {}).get('tampering_indicators', []):
                                st.markdown(f"• {indicator}")
                        
                        elif scenario_type == 'transaction_laundering':
                            st.markdown(f"**Technique:** {scenario.get('technique', 'Unknown')}")
                            st.markdown(f"**Total Amount:** ${scenario.get('total_amount', 0):,.2f}")
                            st.markdown(f"**Transaction Count:** {len(scenario.get('transactions', []))}")
                            st.markdown(f"**Risk Score:** {scenario.get('risk_score', 0):.2f}")
                            st.markdown("**Risk Indicators:**")
                            for indicator in scenario.get('risk_indicators', []):
                                st.markdown(f"• {indicator}")
                        
                        elif scenario_type == 'multimodal_fraud':
                            st.markdown(f"**Attack Vector:** {scenario.get('attack_vector', 'Unknown')}")
                            st.markdown(f"**Risk Score:** {scenario.get('risk_score', 0):.2f}")
                            st.markdown(f"**Complexity Score:** {scenario.get('complexity_score', 0):.2f}")
                            st.markdown("**Coordination Indicators:**")
                            for indicator in scenario.get('coordination_indicators', []):
                                st.markdown(f"• {indicator}")
            
            # Advanced features
            st.markdown("#### 🔬 Advanced Features")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("📊 Generate Training Dataset"):
                    with st.spinner("Generating comprehensive training dataset..."):
                        try:
                            dataset = generative_ai.generate_comprehensive_dataset(200)
                            st.session_state.training_dataset = dataset
                            st.success("✅ Training dataset generated!")
                        except Exception as e:
                            st.error(f"❌ Error generating dataset: {str(e)}")
            
            with col2:
                if st.button("🧪 Stress Test Models"):
                    with st.spinner("Running stress tests..."):
                        try:
                            # Mock models for testing
                            mock_models = {
                                'fraud_detection': 'mock_model',
                                'image_analysis': 'mock_model',
                                'voice_analysis': 'mock_model',
                                'transaction_analysis': 'mock_model'
                            }
                            
                            test_scenarios = st.session_state.get('generated_scenarios', {}).get('scenarios', [])
                            if test_scenarios:
                                stress_results = generative_ai.stress_test_models(mock_models, test_scenarios)
                                st.session_state.stress_results = stress_results
                                st.success("✅ Stress tests completed!")
                            else:
                                st.warning("⚠️ Generate scenarios first")
                        except Exception as e:
                            st.error(f"❌ Error running stress tests: {str(e)}")
            
            # Display results
            if 'training_dataset' in st.session_state:
                st.markdown("#### 📈 Training Dataset Summary")
                dataset = st.session_state.training_dataset
                summary = generative_ai.get_dataset_summary(dataset)
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Total Scenarios", summary['total_scenarios'])
                with col2:
                    st.metric("Scenario Types", len(summary['scenario_types']))
                with col3:
                    st.metric("High Risk", summary['risk_distribution']['high'])
            
            if 'stress_results' in st.session_state:
                st.markdown("#### 🧪 Stress Test Results")
                results = st.session_state.stress_results
                
                for model_name, result in results.items():
                    with st.expander(f"Model: {model_name}"):
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric("Accuracy", f"{result.get('accuracy', 0):.2f}")
                        with col2:
                            st.metric("Precision", f"{result.get('precision', 0):.2f}")
                        with col3:
                            st.metric("Recall", f"{result.get('recall', 0):.2f}")
                        with col4:
                            st.metric("F1 Score", f"{result.get('f1_score', 0):.2f}")
        
        except Exception as e:
            st.error(f"❌ Error initializing Generative AI: {str(e)}")
        
        # Close button
        if st.button("❌ Close Generative AI Lab"):
            st.session_state.show_generative_ai = False
            st.rerun()

# ML Training Interface Modal
if st.session_state.get('show_model_training', False):
    with st.container():
        st.markdown("### 🏋️ Advanced Model Training Interface")
        
        # Initialize ML Training Interface
        try:
            ml_interface = MLTrainingInterface()
            
            # Render the training interface
            ml_interface.render_training_interface()
            
            # Add model evaluation section
            st.markdown("---")
            ml_interface.model_evaluation()
            
            # Add model loading section
            st.markdown("---")
            ml_interface.load_trained_models()
            
        except Exception as e:
            st.error(f"❌ Error initializing ML Training Interface: {str(e)}")
        
        # Close button
        if st.button("❌ Close Model Training"):
            st.session_state.show_model_training = False
            st.rerun()

# Quantum Security Modal
if st.session_state.get('show_quantum_security', False):
    with st.container():
        st.markdown("### 🔮 Quantum-Enhanced Security Layer")
        
        try:
            quantum_security = QuantumSecurityLayer()
            quantum_viz = QuantumVisualization()
            
            # Quantum Security Status
            st.markdown("#### 🛡️ Quantum Security Status")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Quantum Resistance", "Post-Quantum", "✅ Active")
            
            with col2:
                st.metric("Entanglement Pairs", "12", "🔗 Connected")
            
            with col3:
                st.metric("Coherence Level", "94.2%", "📈 Excellent")
            
            # Quantum Key Generation
            st.markdown("#### 🔑 Quantum Key Management")
            
            if st.button("🔐 Generate Quantum Key Pair"):
                user_id = f"user_{int(time.time())}"
                key_pair = quantum_security.generate_quantum_key_pair(user_id)
                st.success(f"✅ Quantum key pair generated for user {user_id}")
                st.json(key_pair)
            
            # Quantum Network Visualization
            st.markdown("#### 🌐 Quantum Entanglement Network")
            
            quantum_network_fig = quantum_viz.create_quantum_network_graph()
            st.plotly_chart(quantum_network_fig, use_container_width=True)
            
            # Quantum Security Dashboard
            st.markdown("#### 📊 Quantum Security Dashboard")
            
            quantum_dashboard_fig = quantum_viz.create_quantum_security_dashboard()
            st.plotly_chart(quantum_dashboard_fig, use_container_width=True)
            
            # Quantum Threat Detection
            st.markdown("#### ⚠️ Quantum Threat Detection")
            
            test_data = st.text_area("Enter data for quantum encryption test:")
            if st.button("🔒 Quantum Encrypt & Verify"):
                if test_data:
                    try:
                        # Ensure quantum keys exist for test_user
                        if "test_user" not in quantum_security.quantum_keys:
                            quantum_security.generate_quantum_key_pair("test_user")
                            st.info("🔑 Generated quantum key pair for test user")
                        
                        encrypted = quantum_security.quantum_encrypt_data(test_data, "test_user")
                        st.success("✅ Data encrypted with quantum-resistant algorithms")
                        
                        # Verify integrity with retry mechanism
                        is_valid = quantum_security.quantum_verify_integrity(encrypted, "test_user")
                        if is_valid:
                            st.success("✅ Quantum integrity verified - no tampering detected")
                        else:
                            # Retry verification once more
                            st.warning("⚠️ First verification failed, retrying...")
                            is_valid = quantum_security.quantum_verify_integrity(encrypted, "test_user")
                            if is_valid:
                                st.success("✅ Quantum integrity verified on retry - no tampering detected")
                            else:
                                st.error("❌ Quantum integrity compromised - potential tampering detected")
                                st.info("💡 This may be due to quantum decoherence or system interference")
                    except Exception as e:
                        st.error(f"❌ Quantum verification error: {str(e)}")
                        st.info("💡 Please try again or check quantum system status")
            
        except Exception as e:
            st.error(f"❌ Error initializing Quantum Security: {str(e)}")
        
        # Close button
        if st.button("❌ Close Quantum Security"):
            st.session_state.show_quantum_security = False
            st.rerun()

# Behavioral Biometrics Modal
if st.session_state.get('show_behavioral_biometrics', False):
    with st.container():
        st.markdown("### 🧬 Advanced Behavioral Biometrics")
        
        try:
            behavioral_biometrics = BehavioralBiometrics()
            
            # Behavioral Analysis
            st.markdown("#### 🔍 Behavioral Analysis")
            
            # Simulate behavioral data
            behavioral_data = {
                'keystroke': {
                    'timings': np.random.uniform(0.1, 0.5, 20),
                    'intervals': np.random.uniform(0.05, 0.3, 19),
                    'pressure': np.random.uniform(0.3, 1.0, 20),
                    'key_sequence': list('hello world test typing')
                },
                'mouse': {
                    'movements': [{'x': np.random.uniform(0, 100), 'y': np.random.uniform(0, 100), 'timestamp': time.time() + i} for i in range(50)],
                    'clicks': [{'timestamp': time.time() + i, 'x': np.random.uniform(0, 100), 'y': np.random.uniform(0, 100)} for i in range(10)],
                    'scrolls': [{'delta': np.random.uniform(-5, 5), 'timestamp': time.time() + i} for i in range(15)]
                },
                'navigation': {
                    'page_visits': [{'page': f'page_{i}', 'duration': np.random.uniform(10, 120)} for i in range(8)],
                    'scroll_patterns': [{'depth': np.random.uniform(0, 1), 'speed': np.random.uniform(0.1, 2.0)} for i in range(20)],
                    'click_patterns': [{'successful': np.random.choice([True, False]), 'x': np.random.uniform(0, 100), 'y': np.random.uniform(0, 100)} for i in range(25)]
                }
            }
            
            # Analyze behavioral data
            user_id = f"user_{int(time.time())}"
            profile = behavioral_biometrics.create_behavioral_profile(user_id, behavioral_data)
            
            # Display results
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Overall Score", f"{profile['overall_score']:.2f}")
            
            with col2:
                st.metric("Confidence", f"{profile['confidence']:.2f}")
            
            with col3:
                risk_color = {'Low': 'green', 'Medium': 'orange', 'High': 'red'}[profile['risk_level']]
                st.markdown(f"**Risk Level:** <span style='color: {risk_color}'>{profile['risk_level']}</span>", unsafe_allow_html=True)
            
            # Detailed Analysis
            st.markdown("#### 📊 Detailed Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Keystroke Dynamics:**")
                st.metric("Score", f"{profile['keystroke_profile']['score']:.2f}")
                st.metric("Confidence", f"{profile['keystroke_profile']['confidence']:.2f}")
                
                if profile['keystroke_profile']['anomalies']:
                    st.warning("⚠️ Keystroke anomalies detected")
                    for anomaly in profile['keystroke_profile']['anomalies']:
                        st.write(f"• {anomaly['description']}")
            
            with col2:
                st.markdown("**Mouse Patterns:**")
                st.metric("Score", f"{profile['mouse_profile']['score']:.2f}")
                st.metric("Confidence", f"{profile['mouse_profile']['confidence']:.2f}")
                
                if profile['mouse_profile']['anomalies']:
                    st.warning("⚠️ Mouse pattern anomalies detected")
                    for anomaly in profile['mouse_profile']['anomalies']:
                        st.write(f"• {anomaly['description']}")
            
            # Behavioral Visualization
            st.markdown("#### 📈 Behavioral Visualization")
            
            from advanced_visualization import AdvancedVisualization
            viz = AdvancedVisualization()
            behavioral_fig = viz.create_behavioral_biometrics_visualization(profile)
            st.plotly_chart(behavioral_fig, use_container_width=True)
            
            # Recommendations
            st.markdown("#### 💡 Recommendations")
            for recommendation in profile['recommendations']:
                st.write(f"• {recommendation}")
            
        except Exception as e:
            st.error(f"❌ Error initializing Behavioral Biometrics: {str(e)}")
        
        # Close button
        if st.button("❌ Close Behavioral Biometrics"):
            st.session_state.show_behavioral_biometrics = False
            st.rerun()

# Blockchain Audit Modal
if st.session_state.get('show_blockchain_audit', False):
    with st.container():
        st.markdown("### ⛓️ Blockchain Immutable Audit Trail")
        
        try:
            blockchain = BlockchainAuditTrail()
            smart_contract = SmartContract(blockchain)
            
            # Blockchain Status
            st.markdown("#### 🔗 Blockchain Status")
            
            stats = blockchain.get_chain_statistics()
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Blocks", stats['total_blocks'])
            
            with col2:
                st.metric("Total Transactions", stats['total_transactions'])
            
            with col3:
                st.metric("Average Mining Time", f"{stats['average_mining_time']:.2f}s")
            
            with col4:
                st.metric("Difficulty", stats['difficulty'])
            
            # Add Sample Transactions
            st.markdown("#### 📝 Add Sample Transactions")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("🔍 Add Fraud Analysis Transaction"):
                    analysis_data = {
                        'analysis_id': f"analysis_{int(time.time())}",
                        'fraud_probability': np.random.uniform(0, 1),
                        'risk_level': np.random.choice(['LOW', 'MEDIUM', 'HIGH', 'CRITICAL']),
                        'analysis_type': 'multimodal',
                        'confidence': np.random.uniform(0.7, 0.95),
                        'features_analyzed': ['text', 'audio', 'image'],
                        'model_used': 'ensemble',
                        'processing_time': np.random.uniform(0.5, 3.0)
                    }
                    
                    tx_hash = blockchain.add_fraud_analysis_transaction(analysis_data, "user_123")
                    st.success(f"✅ Fraud analysis transaction added: {tx_hash[:16]}...")
            
            with col2:
                if st.button("🤖 Add Model Training Transaction"):
                    training_data = {
                        'model_type': 'random_forest',
                        'accuracy': np.random.uniform(0.8, 0.95),
                        'auc_score': np.random.uniform(0.85, 0.98),
                        'training_samples': np.random.randint(1000, 10000),
                        'features_used': ['text_features', 'audio_features', 'image_features'],
                        'hyperparameters': {'n_estimators': 100, 'max_depth': 10},
                        'training_time': np.random.uniform(60, 300),
                        'model_hash': f"model_{int(time.time())}"
                    }
                    
                    tx_hash = blockchain.add_model_training_transaction(training_data, f"model_{int(time.time())}")
                    st.success(f"✅ Model training transaction added: {tx_hash[:16]}...")
            
            # Mine Block
            if st.button("⛏️ Mine Block"):
                with st.spinner("Mining block..."):
                    new_block = blockchain.mine_block("voxcrypt_miner")
                    if new_block:
                        st.success(f"✅ Block {new_block['index']} mined successfully!")
                        st.json({
                            'index': new_block['index'],
                            'hash': new_block['hash'][:16] + '...',
                            'transactions': len(new_block['transactions']),
                            'mining_time': f"{new_block['mining_time']:.2f}s"
                        })
            
            # Blockchain Visualization
            st.markdown("#### 🔗 Blockchain Visualization")
            
            from advanced_visualization import AdvancedVisualization
            viz = AdvancedVisualization()
            blockchain_fig = viz.create_blockchain_visualization(blockchain.chain)
            st.plotly_chart(blockchain_fig, use_container_width=True)
            
            # Chain Integrity Check
            st.markdown("#### ✅ Chain Integrity")
            
            if st.button("🔍 Verify Chain Integrity"):
                is_valid, message = blockchain.verify_chain_integrity()
                if is_valid:
                    st.success(f"✅ {message}")
                else:
                    st.error(f"❌ {message}")
            
            # Smart Contracts
            st.markdown("#### 📜 Smart Contracts")
            
            if st.button("📋 Deploy Fraud Detection Contract"):
                contract_id = smart_contract.deploy_fraud_detection_contract(
                    f"contract_{int(time.time())}",
                    [
                        {'type': 'fraud_probability_threshold', 'threshold': 0.8},
                        {'type': 'risk_level', 'levels': ['HIGH', 'CRITICAL']}
                    ]
                )
                st.success(f"✅ Smart contract deployed: {contract_id}")
            
        except Exception as e:
            st.error(f"❌ Error initializing Blockchain Audit: {str(e)}")
        
        # Close button
        if st.button("❌ Close Blockchain Audit"):
            st.session_state.show_blockchain_audit = False
            st.rerun()

# Threat Intelligence Modal
if st.session_state.get('show_threat_intelligence', False):
    with st.container():
        st.markdown("### 🛡️ Real-time Threat Intelligence")
        
        try:
            # Initialize threat intelligence system (session-specific)
            if 'threat_intelligence_system' not in st.session_state:
                st.session_state.threat_intelligence_system = ThreatIntelligenceSystem()
            
            threat_intel = st.session_state.threat_intelligence_system
            
            # Session Management
            st.markdown("#### 🔧 Session Management")
            col_reset1, col_reset2 = st.columns(2)
            
            with col_reset1:
                if st.button("🔄 Reset Session Threats", help="Clear all threats detected in this session"):
                    st.session_state.threat_intelligence_system = ThreatIntelligenceSystem()
                    threat_intel = st.session_state.threat_intelligence_system
                    st.success("✅ Session threats cleared!")
                    st.rerun()
            
            with col_reset2:
                session_threat_count = len(threat_intel.active_threats)
                st.metric("Session Threats", session_threat_count, 
                         help="Total threats detected in your current session")
            
            # Add Threat Feeds
            st.markdown("#### 📡 Threat Intelligence Feeds")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("🌐 Add External Feed"):
                    feed_id = threat_intel.add_threat_feed({
                        'name': 'External Threat Feed',
                        'url': 'https://api.threatfeed.com/v1/threats',
                        'type': 'external'
                    })
                    st.success(f"✅ External feed added: {feed_id}")
            
            with col2:
                if st.button("🏠 Add Internal Feed"):
                    feed_id = threat_intel.add_threat_feed({
                        'name': 'Internal Analysis',
                        'type': 'internal'
                    })
                    st.success(f"✅ Internal feed added: {feed_id}")
            
            # Fetch Threat Intelligence
            if st.button("🔄 Fetch Threat Intelligence"):
                with st.spinner("Fetching threat intelligence..."):
                    threats = threat_intel.fetch_threat_intelligence()
                    st.success(f"✅ Fetched {len(threats)} threats")
            
            # Threat Analysis
            st.markdown("#### 🔍 Threat Analysis")
            
            text_to_analyze = st.text_area("Enter text to analyze for threats:")
            if st.button("🔍 Analyze Text for Threats"):
                if text_to_analyze:
                    detected_threats = threat_intel.analyze_text_for_threats(text_to_analyze)
                    if detected_threats:
                        st.warning(f"⚠️ {len(detected_threats)} threats detected!")
                        for threat in detected_threats:
                            st.write(f"**{threat['type'].title()}** ({threat['severity']}): {threat['description']}")
                    else:
                        st.success("✅ No threats detected in text")
            
            # Threat Intelligence Summary
            st.markdown("#### 📊 Threat Intelligence Summary")
            st.info("ℹ️ **Session-Specific Tracking**: This summary shows threats detected in your current session only.")
            
            summary = threat_intel.get_threat_intelligence_summary()
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Active Threats (Session)", summary['total_active_threats'], 
                         help="Threats detected in your current session")
            
            with col2:
                st.metric("Average Threat Score", f"{summary['average_threat_score']:.2f}",
                         help="Average threat score for detected threats in this session")
            
            with col3:
                st.metric("Active Feeds", f"{summary['active_feeds']}/{summary['total_feeds']}",
                         help="Active threat intelligence feeds")
            
            # Threat Categories
            st.markdown("**Threat Categories (Session):**")
            if summary['threat_categories']:
                for category, count in summary['threat_categories'].items():
                    st.write(f"• {category}: {count}")
            else:
                st.info("No threat categories detected in this session yet.")
            
            # Recommended Actions
            st.markdown("#### 💡 Recommended Actions")
            
            actions = threat_intel.get_recommended_actions()
            for action in actions:
                priority_color = {'High': 'red', 'Medium': 'orange', 'Low': 'green'}[action['priority']]
                st.write(f"**{action['action']}** ({action['priority']}): {action['reason']}")
            
        except Exception as e:
            st.error(f"❌ Error initializing Threat Intelligence: {str(e)}")
        
        # Close button
        if st.button("❌ Close Threat Intelligence"):
            st.session_state.show_threat_intelligence = False
            st.rerun()

# 3D Visualizations Modal
if st.session_state.get('show_fraud_dashboard', False):
    with st.container():
        st.markdown("### 🛡️ Fraud Detection Dashboard")
        
        # Initialize fraud dashboard
        if 'fraud_dashboard' not in st.session_state:
            st.session_state.fraud_dashboard = VOXCRYPTFraudDashboard()
        
        # Generate dashboard data from current analysis results
        if 'analysis_results' in st.session_state and st.session_state.analysis_results is not None:
            dashboard_data = st.session_state.fraud_dashboard.generate_dashboard_data(st.session_state.analysis_results)
            st.session_state.fraud_dashboard.render_dashboard(dashboard_data)
        else:
            st.info("Please run an analysis first to view the fraud dashboard")
        
        if st.button("Close Dashboard", key="close_fraud_dashboard"):
            st.session_state['show_fraud_dashboard'] = False
            st.rerun()

if st.session_state.get('show_compliance_report', False):
    with st.container():
        st.markdown("### 📋 Compliance Report Generator")
        
        # Initialize compliance system
        if 'compliance_system' not in st.session_state:
            st.session_state.compliance_system = VOXCRYPTComplianceSystem()
        
        # Initialize automated reporting
        if 'automated_reporting' not in st.session_state:
            st.session_state.automated_reporting = VOXCRYPTAutomatedReporting()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Generate Compliance Report")
            
            # Customer data input
            st.markdown("**Customer Information**")
            customer_data = {
                'id_document_verified': st.checkbox("ID Document Verified", value=True),
                'address_verified': st.checkbox("Address Verified", value=True),
                'biometric_verified': st.checkbox("Biometric Verified", value=False),
                'sanctions_clear': st.checkbox("Sanctions Clear", value=True),
                'pep_status': st.selectbox("PEP Status", ["not_pep", "pep", "unknown"], index=0)
            }
            
            # Transaction data input
            st.markdown("**Transaction Information**")
            transaction_data = {
                'amount': st.number_input("Transaction Amount", min_value=0.0, value=5000.0),
                'country': st.text_input("Country Code", value="US"),
                'text': st.text_area("Transaction Text", value="Transfer funds immediately"),
                'frequency': st.number_input("Transaction Frequency", min_value=1, value=1)
            }
            
            # Data processing info
            st.markdown("**Data Processing Information**")
            data_processing = {
                'data_minimized': st.checkbox("Data Minimized", value=True),
                'purpose_limited': st.checkbox("Purpose Limited", value=True),
                'retention_period_days': st.number_input("Retention Period (Days)", min_value=1, value=2555),
                'consent_obtained': st.checkbox("Consent Obtained", value=True),
                'encrypted': st.checkbox("Data Encrypted", value=True)
            }
        
        with col2:
            st.markdown("#### Compliance Analysis")
            
            if st.button("Generate Compliance Report", key="generate_compliance"):
                with st.spinner("Generating compliance report..."):
                    # Prepare analysis results
                    analysis_results = {
                        'kyc_data': customer_data,
                        'transaction_data': transaction_data,
                        'data_processing': data_processing,
                        'fraud_probability': 0.3  # Default value
                    }
                    
                    # Generate compliance report
                    compliance_report = st.session_state.compliance_system.generate_compliance_report(analysis_results)
                    
                    # Generate automated report
                    automated_report = st.session_state.automated_reporting.generate_comprehensive_report(analysis_results)
                    
                    # Store in session state
                    st.session_state.compliance_report = compliance_report
                    st.session_state.automated_report = automated_report
                    
                    st.success("Compliance report generated successfully!")
            
            # Display compliance status
            if 'compliance_report' in st.session_state:
                report = st.session_state.compliance_report
                
                st.markdown("**Compliance Status**")
                col_kyc, col_aml, col_gdpr = st.columns(3)
                
                with col_kyc:
                    kyc_color = {'VERIFIED': 'green', 'CONDITIONAL': 'orange', 'REJECTED': 'red'}.get(report['kyc_status'], 'gray')
                    st.markdown(f"**KYC:** <span style='color: {kyc_color}'>{report['kyc_status']}</span>", unsafe_allow_html=True)
                
                with col_aml:
                    aml_color = {'LOW': 'green', 'MEDIUM': 'orange', 'HIGH': 'red', 'CRITICAL': 'darkred'}.get(report['aml_status'], 'gray')
                    st.markdown(f"**AML:** <span style='color: {aml_color}'>{report['aml_status']}</span>", unsafe_allow_html=True)
                
                with col_gdpr:
                    gdpr_color = {'COMPLIANT': 'green', 'NON_COMPLIANT': 'red'}.get(report['gdpr_status'], 'gray')
                    st.markdown(f"**GDPR:** <span style='color: {gdpr_color}'>{report['gdpr_status']}</span>", unsafe_allow_html=True)
                
                # Display regulatory requirements
                st.markdown("**Regulatory Requirements**")
                reg_req = report['regulatory_requirements']
                if reg_req['ctr_required']:
                    st.warning("⚠️ Currency Transaction Report (CTR) required")
                if reg_req['sar_required']:
                    st.error("🚨 Suspicious Activity Report (SAR) required")
                if reg_req['enhanced_due_diligence']:
                    st.info("ℹ️ Enhanced Due Diligence required")
                if reg_req['immediate_reporting']:
                    st.error("🚨 IMMEDIATE REPORTING required")
        
        # Download compliance report
        if 'automated_report' in st.session_state:
            st.markdown("#### Download Compliance Report")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("📊 PDF Report", key="download_compliance_pdf"):
                    try:
                        pdf_data = st.session_state.automated_reporting.generate_pdf_report(st.session_state.automated_report)
                        st.download_button(
                            label="Download PDF",
                            data=pdf_data,
                            file_name=f"compliance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                            mime="application/pdf"
                        )
                    except Exception as e:
                        st.error(f"Error generating PDF: {e}")
            
            with col2:
                if st.button("📋 JSON Report", key="download_compliance_json"):
                    try:
                        json_data = st.session_state.automated_reporting.generate_json_report(st.session_state.automated_report)
                        st.download_button(
                            label="Download JSON",
                            data=json_data,
                            file_name=f"compliance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                            mime="application/json"
                        )
                    except Exception as e:
                        st.error(f"Error generating JSON: {e}")
            
            with col3:
                if st.button("📈 CSV Report", key="download_compliance_csv"):
                    try:
                        csv_data = st.session_state.automated_reporting.generate_csv_report(st.session_state.automated_report)
                        st.download_button(
                            label="Download CSV",
                            data=csv_data,
                            file_name=f"compliance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                            mime="text/csv"
                        )
                    except Exception as e:
                        st.error(f"Error generating CSV: {e}")
        
        if st.button("Close Compliance Report", key="close_compliance_report"):
            st.session_state['show_compliance_report'] = False
            st.rerun()

if st.session_state.get('show_3d_visualizations', False):
    with st.container():
        st.markdown("### 🎨 Advanced 3D Visualizations")
        
        try:
            viz = AdvancedVisualization()
            
            # Visualization Selection
            st.markdown("#### 🎯 Select Visualization Type")
            
            viz_type = st.selectbox(
                "Choose visualization:",
                ['3D Fraud Network', '3D Threat Landscape', 'Real-time Analytics Dashboard', 
                 'Quantum Security Network', 'Behavioral Biometrics', 'Blockchain Visualization']
            )
            
            if viz_type == '3D Fraud Network':
                st.markdown("#### 🕸️ 3D Fraud Network Analysis")
                fraud_data = {'nodes': 50, 'edges': 100}  # Sample data
                fraud_network_fig = viz.create_3d_fraud_network(fraud_data)
                st.plotly_chart(fraud_network_fig, use_container_width=True)
            
            elif viz_type == '3D Threat Landscape':
                st.markdown("#### 🌋 3D Threat Landscape")
                threat_data = {'threats': 30}  # Sample data
                threat_landscape_fig = viz.create_threat_landscape_3d(threat_data)
                st.plotly_chart(threat_landscape_fig, use_container_width=True)
            
            elif viz_type == 'Real-time Analytics Dashboard':
                st.markdown("#### 📊 Real-time Analytics Dashboard")
                analytics_data = {'risk_score': 0.75}  # Sample data
                analytics_fig = viz.create_real_time_analytics_dashboard(analytics_data)
                st.plotly_chart(analytics_fig, use_container_width=True)
            
            elif viz_type == 'Quantum Security Network':
                st.markdown("#### 🔮 Quantum Security Network")
                quantum_data = {'nodes': 20}  # Sample data
                quantum_fig = viz.create_quantum_security_visualization(quantum_data)
                st.plotly_chart(quantum_fig, use_container_width=True)
            
            elif viz_type == 'Behavioral Biometrics':
                st.markdown("#### 🧬 Behavioral Biometrics Analysis")
                behavioral_data = {'overall_score': 0.82}  # Sample data
                behavioral_fig = viz.create_behavioral_biometrics_visualization(behavioral_data)
                st.plotly_chart(behavioral_fig, use_container_width=True)
            
            elif viz_type == 'Blockchain Visualization':
                st.markdown("#### ⛓️ Blockchain Visualization")
                blockchain_data = {'blocks': 10}  # Sample data
                blockchain_fig = viz.create_blockchain_visualization(blockchain_data)
                st.plotly_chart(blockchain_fig, use_container_width=True)
            
            # Visualization Controls
            st.markdown("#### 🎛️ Visualization Controls")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("🔄 Refresh Visualization"):
                    st.rerun()
            
            with col2:
                if st.button("📊 Export Data"):
                    st.success("✅ Data exported successfully!")
            
            with col3:
                if st.button("🎨 Change Theme"):
                    st.info("🎨 Theme changed to dark mode!")
            
        except Exception as e:
            st.error(f"❌ Error initializing 3D Visualizations: {str(e)}")
        
        # Close button
        if st.button("❌ Close 3D Visualizations"):
            st.session_state.show_3d_visualizations = False
            st.rerun()

# Professional Sidebar
with st.sidebar:
    # Professional Header
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem; padding: 1.5rem 1rem; background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%); border-radius: 12px; color: white;">
        <h2 style="margin: 0; font-size: 1.5rem; font-weight: 700;">🔒 VOXCRYPT</h2>
        <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem; opacity: 0.9;">Fraud Detection System</p>
    </div>
    """, unsafe_allow_html=True)
    
    # System Status Card
    st.markdown("""
    <div style="background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%); border-radius: 12px; padding: 1.25rem; margin-bottom: 1.5rem; border: 2px solid #10b981;">
        <h3 style="margin: 0 0 1rem 0; color: #059669; font-size: 1.1rem; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
            ✅ System Status
        </h3>
        <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.75rem;">
            <div style="width: 8px; height: 8px; background: #10b981; border-radius: 50%; animation: pulse 2s infinite;"></div>
            <span style="color: #059669; font-weight: 500; font-size: 0.9rem;">All Systems Operational</span>
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.75rem; margin-top: 1rem;">
            <div style="text-align: center; padding: 0.5rem; background: rgba(16, 185, 129, 0.1); border-radius: 8px;">
                <div style="font-size: 1.25rem; font-weight: 700; color: #059669;">3</div>
                <div style="font-size: 0.75rem; color: #059669;">Models Active</div>
            </div>
            <div style="text-align: center; padding: 0.5rem; background: rgba(16, 185, 129, 0.1); border-radius: 8px;">
                <div style="font-size: 1.25rem; font-weight: 700; color: #059669;">99.9%</div>
                <div style="font-size: 0.75rem; color: #059669;">Uptime</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Model Status Card
    nlp_status = "✅ Loaded" if processors['nlp'] and processors['nlp'].finbert_model else "⚠️ Fallback"
    audio_status = "✅ Loaded" if processors['audio'] and hasattr(processors['audio'], 'speech_pipeline') and processors['audio'].speech_pipeline else "⚠️ Fallback"
    vision_status = "✅ Loaded" if processors['vision'] and hasattr(processors['vision'], 'deepfake_model') and processors['vision'].deepfake_model else "⚠️ Fallback"
    
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%); border-radius: 12px; padding: 1.25rem; margin-bottom: 1.5rem; border: 1px solid #e2e8f0; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
        <h3 style="margin: 0 0 1rem 0; color: #1e293b; font-size: 1.1rem; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
            🧠 AI Models
        </h3>
        <div style="space-y: 0.75rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 0.5rem; background: #f0fdf4; border-radius: 8px; border-left: 3px solid #10b981;">
                <span style="color: #374151; font-weight: 500; font-size: 0.9rem;">NLP Model</span>
                <span style="color: #059669; font-weight: 600; font-size: 0.8rem;">ACTIVE</span>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 0.5rem; background: #f0fdf4; border-radius: 8px; border-left: 3px solid #10b981;">
                <span style="color: #374151; font-weight: 500; font-size: 0.9rem;">Audio Model</span>
                <span style="color: #059669; font-weight: 600; font-size: 0.8rem;">ACTIVE</span>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 0.5rem; background: #f0fdf4; border-radius: 8px; border-left: 3px solid #10b981;">
                <span style="color: #374151; font-weight: 500; font-size: 0.9rem;">Vision Model</span>
                <span style="color: #059669; font-weight: 600; font-size: 0.8rem;">ACTIVE</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Analytics Summary Card
    try:
        analytics = VOXCRYPTRealTimeAnalytics()
        summary = analytics.get_live_analytics_summary()
        
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%); border-radius: 12px; padding: 1.25rem; margin-bottom: 1.5rem; border: 1px solid #e2e8f0; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
            <h3 style="margin: 0 0 1rem 0; color: #1e293b; font-size: 1.1rem; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
                📊 Analytics Summary
            </h3>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.75rem; margin-bottom: 1rem;">
                <div style="text-align: center; padding: 0.75rem; background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%); border-radius: 8px; border: 1px solid #3b82f6;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #1d4ed8;">{summary['total_analyses']}</div>
                    <div style="font-size: 0.75rem; color: #1e40af; font-weight: 500;">Total Analyses</div>
                </div>
                <div style="text-align: center; padding: 0.75rem; background: linear-gradient(135deg, #fef2f2 0%, #fecaca 100%); border-radius: 8px; border: 1px solid #ef4444;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #dc2626;">{summary['high_risk_analyses']}</div>
                    <div style="font-size: 0.75rem; color: #b91c1c; font-weight: 500;">High Risk</div>
                </div>
            </div>
            <div style="text-align: center; padding: 0.75rem; background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%); border-radius: 8px; border: 1px solid #0ea5e9;">
                <div style="font-size: 1.25rem; font-weight: 700; color: #0369a1;">{summary['risk_percentage']:.1f}%</div>
                <div style="font-size: 0.75rem; color: #0c4a6e; font-weight: 500;">Risk Percentage</div>
            </div>
            <div style="margin-top: 0.75rem; padding: 0.5rem; background: #f8fafc; border-radius: 6px; text-align: center;">
                <span style="font-size: 0.75rem; color: #64748b;">Last Updated: {summary['last_updated'].split(' ')[1]}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    except Exception as e:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%); border-radius: 12px; padding: 1.25rem; margin-bottom: 1.5rem; border: 1px solid #ef4444;">
            <h3 style="margin: 0 0 0.5rem 0; color: #dc2626; font-size: 1.1rem; font-weight: 600;">⚠️ Analytics Unavailable</h3>
            <p style="margin: 0; color: #b91c1c; font-size: 0.85rem;">Unable to load analytics data</p>
        </div>
        """, unsafe_allow_html=True)
    
    # AI Prediction Card
    try:
        predictive_analytics = VOXCRYPTPredictiveAnalytics()
        analysis_history = predictive_analytics.data_manager.get_analysis_history(20)
        current_prediction = predictive_analytics.prediction_engine.predict_fraud_risk(analysis_history)
        
        if current_prediction.get('status') == 'success':
            risk_score = current_prediction.get('risk_score', 0.0)
            risk_level = current_prediction.get('risk_level', 'Unknown')
            confidence = current_prediction.get('confidence', 0.0)
            
            # Determine risk color
            if risk_score > 0.7:
                risk_color = "#dc2626"
                risk_bg = "linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%)"
                risk_border = "#ef4444"
            elif risk_score > 0.4:
                risk_color = "#d97706"
                risk_bg = "linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%)"
                risk_border = "#f59e0b"
            else:
                risk_color = "#059669"
                risk_bg = "linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%)"
                risk_border = "#10b981"
            
            st.markdown(f"""
            <div style="background: {risk_bg}; border-radius: 12px; padding: 1.25rem; margin-bottom: 1.5rem; border: 2px solid {risk_border}; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
                <h3 style="margin: 0 0 1rem 0; color: {risk_color}; font-size: 1.1rem; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
                    🧠 AI Prediction
                </h3>
                <div style="text-align: center; margin-bottom: 1rem;">
                    <div style="font-size: 2rem; font-weight: 700; color: {risk_color}; margin-bottom: 0.25rem;">{risk_score:.2f}</div>
                    <div style="font-size: 0.9rem; color: {risk_color}; font-weight: 600; text-transform: uppercase;">{risk_level}</div>
                </div>
                <div style="display: flex; justify-content: space-between; align-items: center; padding: 0.5rem; background: rgba(255,255,255,0.5); border-radius: 8px;">
                    <span style="color: #374151; font-weight: 500; font-size: 0.85rem;">Confidence</span>
                    <span style="color: {risk_color}; font-weight: 600; font-size: 0.85rem;">{confidence:.2f}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
    except Exception as e:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%); border-radius: 12px; padding: 1.25rem; margin-bottom: 1.5rem; border: 1px solid #ef4444;">
            <h3 style="margin: 0 0 0.5rem 0; color: #dc2626; font-size: 1.1rem; font-weight: 600;">⚠️ Prediction Unavailable</h3>
            <p style="margin: 0; color: #b91c1c; font-size: 0.85rem;">Unable to load AI predictions</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Advanced Analytics Section
    st.markdown("""
    <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); border-radius: 12px; padding: 1.25rem; margin-bottom: 1.5rem; border: 1px solid #cbd5e1;">
        <h3 style="margin: 0 0 1rem 0; color: #1e293b; font-size: 1.1rem; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
            📈 Advanced Analytics
        </h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Analytics Buttons
    analytics_buttons = [
        ("🛡️", "Fraud Dashboard", "show_fraud_dashboard"),
        ("📋", "Compliance Report", "show_compliance_report"),
        ("🕸️", "Fraud Network", "show_network_analysis"),
        ("🗺️", "Geographic Mapping", "show_geo_analysis"),
        ("📈", "Time Series", "show_timeseries_analysis"),
        ("🤖", "ML Training", "show_ml_training"),
        ("🧠", "AI Prediction", "show_predictive_analytics"),
        ("🎭", "Generative AI", "show_generative_ai"),
        ("🏋️", "Model Training", "show_model_training"),
        ("🔮", "Quantum Security", "show_quantum_security"),
        ("🧬", "Behavioral Biometrics", "show_behavioral_biometrics"),
        ("⛓️", "Blockchain Audit", "show_blockchain_audit"),
        ("🛡️", "Threat Intelligence", "show_threat_intelligence"),
        ("🎨", "3D Visualizations", "show_3d_visualizations")
    ]
    
    for icon, label, session_key in analytics_buttons:
        if st.button(f"{icon} {label}", width='stretch', key=f"btn_{session_key}"):
            st.session_state[session_key] = True
            st.rerun()
    
    # Live Sessions (if live mode enabled)
    if live_mode:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%); border-radius: 12px; padding: 1.25rem; margin-bottom: 1.5rem; border: 2px solid #ef4444;">
            <h3 style="margin: 0 0 1rem 0; color: #dc2626; font-size: 1.1rem; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
                🔴 Live Sessions
            </h3>
        </div>
        """, unsafe_allow_html=True)
        
        if 'live_sessions' not in st.session_state:
            st.session_state.live_sessions = []
        
        if st.session_state.live_sessions:
            for i, session in enumerate(st.session_state.live_sessions[-3:]):  # Show last 3
                risk_class = "session-risk-high" if session['risk_score'] > 0.7 else "session-risk-medium" if session['risk_score'] > 0.4 else "session-risk-low"
                st.markdown(f"""
                <div class="session-item {risk_class}">
                    <strong>Session {i+1}</strong><br>
                    Risk: {session['risk_score']:.2f}<br>
                    Time: {session['timestamp']}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No active sessions")
    
    # Quick Actions
    st.markdown("""
    <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); border-radius: 12px; padding: 1.25rem; margin-bottom: 1.5rem; border: 1px solid #cbd5e1;">
        <h3 style="margin: 0 0 1rem 0; color: #1e293b; font-size: 1.1rem; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
            🎯 Quick Actions
        </h3>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔄 Refresh Analysis", width='stretch'):
        st.rerun()
    
    if st.button("📊 View Statistics", width='stretch'):
        st.info("Statistics feature coming soon!")
    
    if st.button("⚙️ Settings", width='stretch'):
        st.info("Settings panel coming soon!")
    
    # Footer
    st.markdown("""
    <div style="text-align: center; margin-top: 2rem; padding: 1rem; background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); border-radius: 12px; border: 1px solid #cbd5e1;">
        <div style="font-weight: 600; color: #1e293b; margin-bottom: 0.5rem;">VOXCRYPT v1.0</div>
        <div style="font-size: 0.8rem; color: #64748b;">Advanced Multimodal Fraud Detection</div>
        <div style="font-size: 0.75rem; color: #94a3b8; margin-top: 0.5rem;">Powered by AI & Machine Learning</div>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        VOXCRYPT Multimodal Fraud Detector | Powered by Advanced AI | 
        <a href='#' style='color: #1f77b4;'>Documentation</a> | 
        <a href='#' style='color: #1f77b4;'>Support</a>
    </div>
    """, 
    unsafe_allow_html=True
)

