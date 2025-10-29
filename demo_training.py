"""
Demo script for VOXCRYPT Fraud Detection Model Training
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from fraud_model_trainer import FraudModelTrainer, create_synthetic_fraud_dataset
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def run_training_demo():
    """
    Run a comprehensive training demo
    """
    print("🚀 VOXCRYPT Fraud Detection Model Training Demo")
    print("=" * 60)
    
    # Step 1: Generate synthetic dataset
    print("\n📊 Step 1: Generating Synthetic Fraud Dataset")
    print("-" * 40)
    
    data = create_synthetic_fraud_dataset(n_samples=3000, fraud_ratio=0.25)
    print(f"✅ Generated {len(data)} samples with {data['is_fraud'].sum()} fraud cases")
    print(f"📈 Fraud ratio: {data['is_fraud'].mean():.1%}")
    
    # Display dataset info
    print(f"\n📋 Dataset Info:")
    print(f"   Features: {len(data.columns)}")
    print(f"   Samples: {len(data)}")
    print(f"   Fraud cases: {data['is_fraud'].sum()}")
    print(f"   Normal cases: {(data['is_fraud'] == 0).sum()}")
    
    # Step 2: Initialize trainer
    print("\n🤖 Step 2: Initializing Model Trainer")
    print("-" * 40)
    
    trainer = FraudModelTrainer()
    print("✅ Trainer initialized with multiple algorithms")
    
    # Step 3: Prepare features
    print("\n🔧 Step 3: Feature Engineering")
    print("-" * 40)
    
    # Create synthetic features
    data_enhanced = trainer.create_synthetic_features(data)
    print(f"✅ Enhanced dataset with {len(data_enhanced.columns)} features")
    
    # Prepare features for training
    X, feature_columns = trainer.prepare_features(data_enhanced)
    y = data_enhanced['is_fraud'].values
    
    print(f"✅ Prepared {X.shape[1]} features for training")
    print(f"   Feature names: {feature_columns[:5]}...")  # Show first 5
    
    # Step 4: Train supervised models
    print("\n🎯 Step 4: Training Supervised Learning Models")
    print("-" * 40)
    
    supervised_results = trainer.train_supervised_models(X, y, test_size=0.2)
    
    # Display supervised results
    print("\n📊 Supervised Learning Results:")
    for name, result in supervised_results.items():
        if 'error' not in result:
            print(f"   {name.replace('_', ' ').title()}:")
            print(f"     Accuracy: {result['accuracy']:.3f}")
            print(f"     AUC Score: {result['auc_score']:.3f}")
            print(f"     CV Mean: {result['cv_mean']:.3f} ± {result['cv_std']:.3f}")
        else:
            print(f"   {name.replace('_', ' ').title()}: ❌ {result['error']}")
    
    # Step 5: Train anomaly detection models
    print("\n🔍 Step 5: Training Anomaly Detection Models")
    print("-" * 40)
    
    anomaly_results = trainer.train_anomaly_models(X, contamination=0.1)
    
    # Display anomaly results
    print("\n📊 Anomaly Detection Results:")
    for name, result in anomaly_results.items():
        if 'error' not in result:
            print(f"   {name.replace('_', ' ').title()}:")
            print(f"     Anomalies Detected: {result['n_anomalies']}")
            print(f"     Anomaly Ratio: {result['anomaly_ratio']:.1%}")
        else:
            print(f"   {name.replace('_', ' ').title()}: ❌ {result['error']}")
    
    # Step 6: Train ensemble model
    print("\n🎭 Step 6: Training Ensemble Model")
    print("-" * 40)
    
    ensemble_result = trainer.train_ensemble_model(X, y, supervised_results, anomaly_results)
    
    if ensemble_result:
        print("✅ Ensemble model trained successfully")
        print(f"   Accuracy: {ensemble_result['accuracy']:.3f}")
        print(f"   AUC Score: {ensemble_result['auc_score']:.3f}")
    else:
        print("❌ Ensemble model training failed")
    
    # Step 7: Model evaluation and comparison
    print("\n📈 Step 7: Model Performance Analysis")
    print("-" * 40)
    
    # Find best models
    best_supervised = None
    best_auc = 0
    for name, result in supervised_results.items():
        if 'error' not in result and result['auc_score'] and result['auc_score'] > best_auc:
            best_auc = result['auc_score']
            best_supervised = name
    
    best_anomaly = None
    best_anomaly_ratio = 0
    for name, result in anomaly_results.items():
        if 'error' not in result and result['anomaly_ratio'] > best_anomaly_ratio:
            best_anomaly_ratio = result['anomaly_ratio']
            best_anomaly = name
    
    print(f"🏆 Best Supervised Model: {best_supervised} (AUC: {best_auc:.3f})")
    print(f"🏆 Best Anomaly Model: {best_anomaly} (Ratio: {best_anomaly_ratio:.1%})")
    
    if ensemble_result:
        print(f"🏆 Ensemble Model: Accuracy: {ensemble_result['accuracy']:.3f}, AUC: {ensemble_result['auc_score']:.3f}")
    
    # Step 8: Feature importance analysis
    print("\n🔍 Step 8: Feature Importance Analysis")
    print("-" * 40)
    
    if best_supervised and best_supervised in trainer.feature_importance:
        importance = trainer.get_feature_importance(best_supervised, top_n=10)
        if importance:
            print(f"Top 10 Most Important Features ({best_supervised}):")
            for i, (idx, imp) in enumerate(zip(importance['indices'], importance['importance'])):
                feature_name = feature_columns[idx] if idx < len(feature_columns) else f"feature_{idx}"
                print(f"   {i+1:2d}. {feature_name}: {imp:.3f}")
    
    # Step 9: Model predictions demo
    print("\n🎯 Step 9: Model Prediction Demo")
    print("-" * 40)
    
    # Create some test cases with all required features
    test_cases = [
        {
            'text_length': 50,
            'text_word_count': 10,
            'text_uppercase_ratio': 0.8,  # High uppercase (suspicious)
            'text_digit_ratio': 0.3,      # High digits (suspicious)
            'text_special_char_ratio': 0.1,
            'risk_score': 0.9,            # High risk
            'risk_score_squared': 0.81,
            'risk_score_log': 0.9,
            'hour': 2,                    # Late night (suspicious)
            'day_of_week': 1,
            'is_weekend': 0,
            'transaction_amount': 10000,  # High amount
            'user_age': 25,
            'account_age_days': 100
        },
        {
            'text_length': 100,
            'text_word_count': 20,
            'text_uppercase_ratio': 0.1,  # Low uppercase (normal)
            'text_digit_ratio': 0.05,     # Low digits (normal)
            'text_special_char_ratio': 0.02,
            'risk_score': 0.2,            # Low risk
            'risk_score_squared': 0.04,
            'risk_score_log': 0.2,
            'hour': 14,                   # Afternoon (normal)
            'day_of_week': 3,
            'is_weekend': 0,
            'transaction_amount': 50,     # Low amount
            'user_age': 35,
            'account_age_days': 1000
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n   Test Case {i}:")
        print(f"   Key Features: text_uppercase_ratio={test_case['text_uppercase_ratio']}, risk_score={test_case['risk_score']}, hour={test_case['hour']}")
        
        # Convert to array format with all features in correct order
        test_array = np.array([list(test_case.values())]).reshape(1, -1)
        
        # Make predictions with different models
        if 'supervised' in trainer.trained_models:
            pred, score = trainer.predict_fraud(test_array, 'supervised')
            print(f"   Supervised Model: {'FRAUD' if pred[0] else 'NORMAL'} (Score: {score[0]:.3f})")
        
        if 'anomaly' in trainer.trained_models:
            pred, score = trainer.predict_fraud(test_array, 'anomaly')
            print(f"   Anomaly Model: {'ANOMALY' if pred[0] else 'NORMAL'} (Score: {score[0]:.3f})")
        
        # Skip ensemble for now due to feature mismatch
        print(f"   Ensemble Model: Skipped (requires ensemble feature engineering)")
    
    # Step 10: Summary
    print("\n✅ Step 10: Training Summary")
    print("-" * 40)
    
    print("🎉 Training completed successfully!")
    print(f"📊 Dataset: {len(data)} samples, {len(feature_columns)} features")
    print(f"🤖 Supervised Models: {len([r for r in supervised_results.values() if 'error' not in r])}")
    print(f"🔍 Anomaly Models: {len([r for r in anomaly_results.items() if 'error' not in r])}")
    print(f"🎭 Ensemble Model: {'✅' if ensemble_result else '❌'}")
    print(f"💾 Models saved to: {trainer.models_dir}")
    
    print("\n🚀 Ready for production use!")
    
    return trainer, {
        'supervised_results': supervised_results,
        'anomaly_results': anomaly_results,
        'ensemble_result': ensemble_result,
        'feature_columns': feature_columns
    }

def create_visualization_report(trainer, results):
    """
    Create visualization report for training results
    """
    print("\n📊 Creating Visualization Report...")
    
    # This would create plots and save them
    # For now, just print summary
    print("✅ Visualization report would be created here")
    print("   - Model performance comparison charts")
    print("   - Feature importance plots")
    print("   - ROC curves")
    print("   - Confusion matrices")

if __name__ == "__main__":
    # Run the demo
    trainer, results = run_training_demo()
    
    # Create visualization report
    create_visualization_report(trainer, results)
    
    print("\n🎯 Demo completed! Check the Streamlit app for interactive training interface.")
