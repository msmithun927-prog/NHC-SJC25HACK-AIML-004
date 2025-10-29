#!/usr/bin/env python3
"""
Simple training script that works around the complex model trainer
"""

import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score
import joblib
import os
sys.path.append('src')

from model_trainer import VOXCRYPTModelTrainer

def train_simple_models():
    """Train simple models for each modality"""
    
    print("=" * 60)
    print("VOXCRYPT SIMPLE MODEL TRAINING")
    print("=" * 60)
    
    # Initialize trainer for data generation
    trainer = VOXCRYPTModelTrainer()
    
    # Generate data
    print("Generating training data...")
    datasets = trainer.generate_synthetic_data(n_samples=5000)
    
    # Create models directory
    os.makedirs("models", exist_ok=True)
    
    results = {}
    
    # Train text fraud model
    print("\nTraining text fraud model...")
    text_data = datasets['text_fraud']
    
    # Prepare features (exclude text and target)
    X_text = text_data[['keyword_score', 'sentiment_score', 'text_length', 'word_count']]
    y_text = text_data['is_fraud']
    
    # Split and scale
    X_train, X_test, y_train, y_test = train_test_split(X_text, y_text, test_size=0.2, random_state=42)
    scaler_text = StandardScaler()
    X_train_scaled = scaler_text.fit_transform(X_train)
    X_test_scaled = scaler_text.transform(X_test)
    
    # Train model
    model_text = RandomForestClassifier(n_estimators=100, random_state=42)
    model_text.fit(X_train_scaled, y_train)
    
    # Evaluate
    accuracy = model_text.score(X_test_scaled, y_test)
    y_pred_proba = model_text.predict_proba(X_test_scaled)[:, 1]
    auc = roc_auc_score(y_test, y_pred_proba)
    
    print(f"  Text fraud model - Accuracy: {accuracy:.3f}, AUC: {auc:.3f}")
    
    # Save model
    joblib.dump(model_text, "models/text_fraud_model.joblib")
    joblib.dump(scaler_text, "models/text_fraud_scaler.joblib")
    
    results['text_fraud'] = {'accuracy': accuracy, 'auc': auc}
    
    # Train audio stress model (regression)
    print("\nTraining audio stress model...")
    audio_stress_data = datasets['audio_stress']
    
    X_audio_stress = audio_stress_data[['energy_variation', 'pitch_variation', 'jitter', 'shimmer', 'hnr', 'tremor_score', 'breathing_score']]
    y_audio_stress = audio_stress_data['is_stressed']  # Use classification target instead of regression
    
    X_train, X_test, y_train, y_test = train_test_split(X_audio_stress, y_audio_stress, test_size=0.2, random_state=42)
    scaler_audio_stress = StandardScaler()
    X_train_scaled = scaler_audio_stress.fit_transform(X_train)
    X_test_scaled = scaler_audio_stress.transform(X_test)
    
    model_audio_stress = RandomForestClassifier(n_estimators=100, random_state=42)
    model_audio_stress.fit(X_train_scaled, y_train)
    
    accuracy = model_audio_stress.score(X_test_scaled, y_test)
    y_pred_proba = model_audio_stress.predict_proba(X_test_scaled)[:, 1]
    auc = roc_auc_score(y_test, y_pred_proba)
    
    print(f"  Audio stress model - Accuracy: {accuracy:.3f}, AUC: {auc:.3f}")
    
    joblib.dump(model_audio_stress, "models/audio_stress_model.joblib")
    joblib.dump(scaler_audio_stress, "models/audio_stress_scaler.joblib")
    
    results['audio_stress'] = {'accuracy': accuracy, 'auc': auc}
    
    # Train audio spoofing model
    print("\nTraining audio spoofing model...")
    audio_spoofing_data = datasets['audio_spoofing']
    
    X_audio_spoofing = audio_spoofing_data[['spectral_flatness', 'cepstral_distance', 'phase_regularity', 'freq_artifacts', 'temporal_consistency', 'voice_quality']]
    y_audio_spoofing = audio_spoofing_data['is_spoofed']
    
    X_train, X_test, y_train, y_test = train_test_split(X_audio_spoofing, y_audio_spoofing, test_size=0.2, random_state=42)
    scaler_audio_spoofing = StandardScaler()
    X_train_scaled = scaler_audio_spoofing.fit_transform(X_train)
    X_test_scaled = scaler_audio_spoofing.transform(X_test)
    
    model_audio_spoofing = RandomForestClassifier(n_estimators=100, random_state=42)
    model_audio_spoofing.fit(X_train_scaled, y_train)
    
    accuracy = model_audio_spoofing.score(X_test_scaled, y_test)
    y_pred_proba = model_audio_spoofing.predict_proba(X_test_scaled)[:, 1]
    auc = roc_auc_score(y_test, y_pred_proba)
    
    print(f"  Audio spoofing model - Accuracy: {accuracy:.3f}, AUC: {auc:.3f}")
    
    joblib.dump(model_audio_spoofing, "models/audio_spoofing_model.joblib")
    joblib.dump(scaler_audio_spoofing, "models/audio_spoofing_scaler.joblib")
    
    results['audio_spoofing'] = {'accuracy': accuracy, 'auc': auc}
    
    # Train image deepfake model
    print("\nTraining image deepfake model...")
    image_deepfake_data = datasets['image_deepfake']
    
    X_image_deepfake = image_deepfake_data[['freq_analysis', 'texture_analysis', 'face_analysis', 'color_analysis', 'edge_analysis', 'noise_analysis']]
    y_image_deepfake = image_deepfake_data['is_deepfake']
    
    X_train, X_test, y_train, y_test = train_test_split(X_image_deepfake, y_image_deepfake, test_size=0.2, random_state=42)
    scaler_image_deepfake = StandardScaler()
    X_train_scaled = scaler_image_deepfake.fit_transform(X_train)
    X_test_scaled = scaler_image_deepfake.transform(X_test)
    
    model_image_deepfake = RandomForestClassifier(n_estimators=100, random_state=42)
    model_image_deepfake.fit(X_train_scaled, y_train)
    
    accuracy = model_image_deepfake.score(X_test_scaled, y_test)
    y_pred_proba = model_image_deepfake.predict_proba(X_test_scaled)[:, 1]
    auc = roc_auc_score(y_test, y_pred_proba)
    
    print(f"  Image deepfake model - Accuracy: {accuracy:.3f}, AUC: {auc:.3f}")
    
    joblib.dump(model_image_deepfake, "models/image_deepfake_model.joblib")
    joblib.dump(scaler_image_deepfake, "models/image_deepfake_scaler.joblib")
    
    results['image_deepfake'] = {'accuracy': accuracy, 'auc': auc}
    
    # Train image forgery model
    print("\nTraining image forgery model...")
    image_forgery_data = datasets['image_forgery']
    
    X_image_forgery = image_forgery_data[['copy_move_score', 'splicing_score', 'exif_inconsistency', 'error_level_analysis', 'noise_inconsistency']]
    y_image_forgery = image_forgery_data['is_forged']
    
    X_train, X_test, y_train, y_test = train_test_split(X_image_forgery, y_image_forgery, test_size=0.2, random_state=42)
    scaler_image_forgery = StandardScaler()
    X_train_scaled = scaler_image_forgery.fit_transform(X_train)
    X_test_scaled = scaler_image_forgery.transform(X_test)
    
    model_image_forgery = RandomForestClassifier(n_estimators=100, random_state=42)
    model_image_forgery.fit(X_train_scaled, y_train)
    
    accuracy = model_image_forgery.score(X_test_scaled, y_test)
    y_pred_proba = model_image_forgery.predict_proba(X_test_scaled)[:, 1]
    auc = roc_auc_score(y_test, y_pred_proba)
    
    print(f"  Image forgery model - Accuracy: {accuracy:.3f}, AUC: {auc:.3f}")
    
    joblib.dump(model_image_forgery, "models/image_forgery_model.joblib")
    joblib.dump(scaler_image_forgery, "models/image_forgery_scaler.joblib")
    
    results['image_forgery'] = {'accuracy': accuracy, 'auc': auc}
    
    # Train multimodal model
    print("\nTraining multimodal fraud model...")
    multimodal_data = datasets['multimodal_fraud']
    
    X_multimodal = multimodal_data[['keyword_score', 'sentiment_score', 'text_length', 'stress_score', 'is_spoofed', 'is_deepfake', 'is_forged']]
    y_multimodal = multimodal_data['is_fraud']
    
    X_train, X_test, y_train, y_test = train_test_split(X_multimodal, y_multimodal, test_size=0.2, random_state=42)
    scaler_multimodal = StandardScaler()
    X_train_scaled = scaler_multimodal.fit_transform(X_train)
    X_test_scaled = scaler_multimodal.transform(X_test)
    
    model_multimodal = RandomForestClassifier(n_estimators=100, random_state=42)
    model_multimodal.fit(X_train_scaled, y_train)
    
    accuracy = model_multimodal.score(X_test_scaled, y_test)
    y_pred_proba = model_multimodal.predict_proba(X_test_scaled)[:, 1]
    auc = roc_auc_score(y_test, y_pred_proba)
    
    print(f"  Multimodal fraud model - Accuracy: {accuracy:.3f}, AUC: {auc:.3f}")
    
    joblib.dump(model_multimodal, "models/multimodal_fraud_model.joblib")
    joblib.dump(scaler_multimodal, "models/multimodal_fraud_scaler.joblib")
    
    results['multimodal_fraud'] = {'accuracy': accuracy, 'auc': auc}
    
    # Summary
    print("\n" + "=" * 60)
    print("TRAINING COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    
    print("\nModel Performance Summary:")
    for model_name, metrics in results.items():
        if 'auc' in metrics:
            print(f"  {model_name:20}: Accuracy: {metrics['accuracy']:.3f}, AUC: {metrics['auc']:.3f}")
        else:
            print(f"  {model_name:20}: Accuracy: {metrics['accuracy']:.3f}")
    
    print(f"\nModels saved to: models/")
    print("All models trained and ready for use!")

if __name__ == "__main__":
    train_simple_models()
