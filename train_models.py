#!/usr/bin/env python3
"""
VOXCRYPT Model Training Script
Train real ML models for fraud detection
"""

import sys
import os
import time
from datetime import datetime

# Add src to path
sys.path.append('src')

from model_trainer import VOXCRYPTModelTrainer

def main():
    """Main training function"""
    
    print("=" * 60)
    print("VOXCRYPT MODEL TRAINING SYSTEM")
    print("=" * 60)
    print(f"Training started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Initialize trainer
    print("Initializing model trainer...")
    trainer = VOXCRYPTModelTrainer(models_dir="models")
    
    # Generate synthetic training data
    print("\nGenerating synthetic training data...")
    start_time = time.time()
    
    datasets = trainer.generate_synthetic_data(n_samples=10000)
    
    generation_time = time.time() - start_time
    print(f"Data generation completed in {generation_time:.2f} seconds")
    
    # Display dataset information
    print("\nDataset Information:")
    print("-" * 30)
    for name, dataset in datasets.items():
        print(f"{name:20}: {len(dataset):6} samples, {len(dataset.columns):2} features")
    
    # Train models
    print("\nStarting model training...")
    training_start = time.time()
    
    results = trainer.train_models(datasets)
    
    training_time = time.time() - training_start
    print(f"\nModel training completed in {training_time:.2f} seconds")
    
    # Display training results
    print("\nTraining Results Summary:")
    print("-" * 40)
    
    for model_name, result in results.items():
        if 'best_algorithm' in result:
            best_algo = result['best_algorithm']
            if 'accuracy' in result['results']:
                accuracy = result['results']['accuracy']
                auc = result['results']['auc_score']
                print(f"{model_name:20}: {best_algo:15} - Acc: {accuracy:.3f}, AUC: {auc:.3f}")
            else:
                r2 = result['results']['r2_score']
                mse = result['results']['mse']
                print(f"{model_name:20}: {best_algo:15} - R²: {r2:.3f}, MSE: {mse:.3f}")
        else:
            print(f"{model_name:20}: Training failed")
    
    # Save models
    print("\nSaving trained models...")
    trainer.save_models()
    
    # Final summary
    total_time = time.time() - start_time
    print(f"\n" + "=" * 60)
    print("TRAINING COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print(f"Total training time: {total_time:.2f} seconds")
    print(f"Models saved to: {trainer.models_dir}/")
    print(f"Training completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Display next steps
    print("\nNext Steps:")
    print("-" * 20)
    print("1. Test the trained models with real data")
    print("2. Integrate models into the Streamlit app")
    print("3. Evaluate model performance on validation data")
    print("4. Fine-tune hyperparameters if needed")
    print("5. Deploy models to production")

if __name__ == "__main__":
    main()

