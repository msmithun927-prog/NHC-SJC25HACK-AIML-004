"""
VOXCRYPT - Multimodal Banking Fraud Detection
Streamlit Frontend Application
"""

import streamlit as st
import os
import tempfile
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import random
import hashlib

# Import our custom processors
from src.nlp_processor import NLPProcessor
from src.audio_processor import AudioProcessor
from src.vision_processor import VisionProcessor
from src.app_logic import AppLogic

# Configure Streamlit page
st.set_page_config(
    page_title="VoxCrypt: Multimodal Fraud Detector (Demo)",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark theme styling
st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
        color: white;
    }
    
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .stTextInput > div > div > input {
        background-color: #262730;
        color: white;
        border: 1px solid #4a4a4a;
    }
    
    .stTextArea > div > div > textarea {
        background-color: #262730;
        color: white;
        border: 1px solid #4a4a4a;
    }
    
    .stSelectbox > div > div > select {
        background-color: #262730;
        color: white;
    }
    
    .stSlider > div > div > div > div {
        background-color: #4a4a4a;
    }
    
    .stDataFrame {
        background-color: #262730;
    }
    
    .stDataFrame table {
        background-color: #262730;
        color: white;
    }
    
    .stDataFrame th {
        background-color: #4a4a4a;
        color: white;
    }
    
    .stDataFrame td {
        background-color: #262730;
        color: white;
    }
    
    .stButton > button {
        background-color: #ff4b4b;
        color: white;
        border: none;
        border-radius: 0.5rem;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    
    .stButton > button:hover {
        background-color: #ff6b6b;
    }
    
    .stCheckbox > div > div > div > label {
        color: white;
    }
    
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: white;
    }
    
    .stMarkdown p {
        color: white;
    }
    
    .stFileUploader > div {
        background-color: #262730;
        border: 2px dashed #4a4a4a;
        border-radius: 0.5rem;
        padding: 2rem;
        text-align: center;
    }
    
    .stFileUploader > div:hover {
        border-color: #ff4b4b;
    }
</style>
""", unsafe_allow_html=True)

def initialize_processors():
    """Initialize all processors"""
    if 'processors' not in st.session_state:
        with st.spinner("Initializing VOXCRYPT processors..."):
            st.session_state.processors = {
                'nlp': NLPProcessor(),
                'audio': AudioProcessor(),
                'vision': VisionProcessor(),
                'app_logic': AppLogic()
            }
    return st.session_state.processors

def perform_analysis(transaction_text, voice_file_path, image_file_path, processors):
    """Perform complete fraud analysis"""
    
    # Text analysis
    text_risk_score, found_keywords = processors['nlp'].analyze_text_risk(transaction_text)
    text_embedding = processors['nlp'].get_text_embedding(transaction_text)
    
    text_risk = {
        'risk_score': text_risk_score,
        'found_keywords': found_keywords,
        'sentiment_positive': text_embedding[0],
        'sentiment_negative': text_embedding[1], 
        'sentiment_neutral': text_embedding[2]
    }
    
    # Audio analysis
    if voice_file_path:
        audio_scores = processors['audio'].analyze_audio(voice_file_path)
    else:
        audio_scores = {
            'vocal_stress_score': 0.0,
            'voice_spoofing_score': 0.0,
            'audio_quality_score': 0.0,
            'analysis_status': 'no_file'
        }
    
    # Image analysis
    if image_file_path:
        image_scores = processors['vision'].analyze_image(image_file_path)
    else:
        image_scores = {
            'forgery_indicator': 0.0,
            'deepfake_score': 0.0,
            'image_quality_score': 0.0,
            'analysis_status': 'no_file'
        }
    
    # Calculate final fraud probability
    fraud_analysis = processors['app_logic'].calculate_fraud_probability(
        text_risk, audio_scores, image_scores
    )
    
    # Combine all results
    return {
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

def generate_synthetic_scenario():
    """Generate a synthetic risky scenario for demo purposes"""
    scenarios = [
        "URGENT: Your account has been SUSPENDED due to suspicious activity! Click here IMMEDIATELY to verify your identity and prevent account closure. This is an EMERGENCY - act now or lose access forever!",
        "CONFIDENTIAL: Unauthorized wire transfer detected for $50,000. Verify your identity NOW or funds will be frozen. Click the secure link to authenticate immediately.",
        "ALERT: Your credit card has been compromised! Immediate action required. Call our fraud department at 1-800-FRAUD-ALERT or click here to verify your account.",
        "URGENT NOTICE: Suspicious login attempt from unknown location. Your account will be locked in 15 minutes unless you verify your identity through this secure portal.",
        "EMERGENCY: Large cash withdrawal request pending approval. Verify your identity immediately or transaction will be cancelled. Time-sensitive - act now!"
    ]
    return random.choice(scenarios)

def display_results_exact(results):
    """Display results in the exact format from the images"""
    
    # Fraud Risk Threshold slider
    st.markdown("**Fraud Risk Threshold**")
    threshold = st.slider("", 0.0, 1.0, 0.5, 0.01, label_visibility="collapsed")
    
    # Main prediction result box
    fraud_prob = results['fraud_probability']
    risk_level = results['risk_level']
    
    if fraud_prob >= threshold:
        if fraud_prob >= 0.8:
            color = "red"
            status = "HIGH FRAUD RISK"
        elif fraud_prob >= 0.6:
            color = "orange" 
            status = "Potential Fraud Detected"
        else:
            color = "yellow"
            status = "Potential Fraud Detected"
        
        st.markdown(f"""
        <div style="background-color: {color}; color: white; padding: 1rem; border-radius: 0.5rem; margin: 1rem 0; text-align: center; font-weight: bold;">
            {status}. Probability: {fraud_prob:.1%}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style="background-color: yellow; color: black; padding: 1rem; border-radius: 0.5rem; margin: 1rem 0; text-align: center; font-weight: bold;">
            Low Fraud Probability: {fraud_prob:.1%} (threshold: {threshold:.1%})
        </div>
        """, unsafe_allow_html=True)
    
    # Voice Spoofing Score
    st.markdown("**Voice Spoofing Score**")
    voice_score = results['audio_analysis'].get('voice_spoofing_score', 0.0)
    st.slider("", 0.0, 1.0, voice_score, 0.01, label_visibility="collapsed")
    
    # Deepfake Score  
    st.markdown("**Deepfake Score**")
    deepfake_score = results['image_analysis'].get('deepfake_score', 0.0)
    st.slider("", 0.0, 1.0, deepfake_score, 0.01, label_visibility="collapsed")
    
    # XAI Keyword Weights Table
    st.markdown("**XAI: Keyword Weights (simulated)**")
    
    # Generate keyword weights based on found keywords
    found_keywords = results['text_analysis'].get('found_keywords', {})
    
    # Create keyword weights table
    keyword_data = []
    for i, (keyword, weight) in enumerate(found_keywords.items()):
        keyword_data.append({
            "keyword": keyword,
            "weight": f"{weight:.4f}"
        })
    
    # Add some additional simulated keywords if none found
    if not keyword_data:
        simulated_keywords = [
            ("urgent", 0.2500),
            ("wire", 0.2000), 
            ("unverified", 0.2000),
            ("cross-border", 0.1500),
            ("confidential", 0.1000),
            ("invoice", 0.0500),
            ("vendor", -0.0500)
        ]
        for keyword, weight in simulated_keywords:
            keyword_data.append({
                "keyword": keyword,
                "weight": f"{weight:.4f}"
            })
    
    # Display as dataframe
    df = pd.DataFrame(keyword_data)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # XAI Reasoning
    st.markdown("**XAI Reasoning**")
    
    reasoning_points = []
    
    # Voice analysis reasoning
    if voice_score > 0.6:
        reasoning_points.append(f"Voice spoofing/emotion risk high: {voice_score:.2f}")
    elif results['audio_analysis'].get('vocal_stress_score', 0) > 0.7:
        reasoning_points.append(f"High vocal stress detected: {results['audio_analysis']['vocal_stress_score']:.2f}")
    
    # Image analysis reasoning
    if deepfake_score > 0.6:
        reasoning_points.append(f"KYC deepfake/morphing indicators high: {deepfake_score:.2f}")
    elif results['image_analysis'].get('forgery_indicator', 0) > 0.6:
        reasoning_points.append(f"Document/image forgery indicators high: {results['image_analysis']['forgery_indicator']:.2f}")
    
    # Text analysis reasoning
    if found_keywords:
        high_risk_keywords = [k for k, v in found_keywords.items() if v > 0.5]
        if high_risk_keywords:
            reasoning_points.append(f"High-risk keywords detected: {', '.join(high_risk_keywords[:3])}")
    
    # Display reasoning
    for point in reasoning_points:
        st.markdown(f"• {point}")
    
    # Blockchain Log
    st.markdown("**Blockchain Log**")
    blockchain_hash = results.get('blockchain_hash', 'unknown')
    st.code(blockchain_hash)

def main():
    """Main application function"""
    
    # Header
    st.markdown('<h1 style="text-align: center; color: white; font-size: 2.5rem; margin-bottom: 2rem;">VoxCrypt: Multimodal Fraud Detector (Demo)</h1>', unsafe_allow_html=True)
    
    # Initialize processors
    processors = initialize_processors()
    
    # Create two-column layout
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Transaction Text / Notes")
        transaction_text = st.text_area(
            "Enter transaction description:",
            value="Transfer $500 to vendor.",
            height=100,
            label_visibility="collapsed"
        )
        
        # Simulation options
        simulate_high_risk = st.checkbox("Toggle: Simulate High-Risk Scenario", value=False)
        deterministic_seed = st.checkbox("Deterministic seed (demo-repeatable)", value=True)
        
        # Model options
        st.markdown("### Model Options")
        use_finbert = st.checkbox("Use FinBERT/BERT (if available)", value=True)
        use_wav2vec = st.checkbox("Use Wav2Vec2 (if available)", value=True)
        use_resnet = st.checkbox("Use ResNet/FaceNet (if available)", value=True)
        enable_fusion = st.checkbox("Enable Cross-Attention Fusion", value=True)
        
        # Generate scenario button
        if st.button("Generate synthetic risky scenario"):
            transaction_text = generate_synthetic_scenario()
            st.rerun()
        
        # File uploads
        st.markdown("### Upload voice call (wav)")
        voice_file = st.file_uploader(
            "Drag and drop file here",
            type=['wav'],
            help="Limit 200MB per file • WAV",
            label_visibility="collapsed"
        )
        
        st.markdown("### Upload ID image (jpg/png)")
        image_file = st.file_uploader(
            "Drag and drop file here",
            type=['jpg', 'jpeg', 'png'],
            help="Limit 200MB per file • JPG, JPEG, PNG",
            label_visibility="collapsed"
        )
        
        # Run prediction button
        run_analysis = st.button("Run Prediction", type="primary", use_container_width=True)
    
    with col2:
        st.markdown("### Prediction Output")
        
        if run_analysis:
            if not transaction_text.strip():
                st.error("Please enter transaction text to analyze.")
            else:
                # Simulate high-risk files if enabled
                voice_file_path = None
                image_file_path = None
                
                if voice_file:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{voice_file.name.split('.')[-1]}") as tmp_file:
                        tmp_file.write(voice_file.getvalue())
                        voice_file_path = tmp_file.name
                
                if image_file:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{image_file.name.split('.')[-1]}") as tmp_file:
                        tmp_file.write(image_file.getvalue())
                        image_file_path = tmp_file.name
                
                # Simulate high-risk files if enabled
                if simulate_high_risk:
                    if not voice_file_path:
                        voice_file_path = "simulated_spoof_audio.wav"
                    if not image_file_path:
                        image_file_path = "simulated_deepfake_image.jpg"
                
                try:
                    # Perform analysis
                    results = perform_analysis(transaction_text, voice_file_path, image_file_path, processors)
                    
                    # Display results in the exact format from the image
                    display_results_exact(results)
                    
                except Exception as e:
                    st.error(f"Error during analysis: {str(e)}")
                    st.exception(e)
                
                finally:
                    # Clean up temporary files
                    if voice_file_path and os.path.exists(voice_file_path):
                        os.unlink(voice_file_path)
                    if image_file_path and os.path.exists(image_file_path):
                        os.unlink(image_file_path)
        else:
            # Show default state
            st.markdown("**Fraud Risk Threshold**")
            threshold = st.slider("", 0.0, 1.0, 0.5, 0.01, label_visibility="collapsed")
            
            st.markdown("**Voice Spoofing Score**")
            voice_score = st.slider("", 0.0, 1.0, 0.0, 0.01, label_visibility="collapsed")
            
            st.markdown("**Deepfake Score**")
            deepfake_score = st.slider("", 0.0, 1.0, 0.0, 0.01, label_visibility="collapsed")
            
            st.info("Click 'Run Prediction' to analyze fraud risk")

if __name__ == "__main__":
    main()