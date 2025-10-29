#!/usr/bin/env python3
"""
Test data generation
"""

import sys
sys.path.append('src')

from model_trainer import VOXCRYPTModelTrainer

# Initialize trainer
trainer = VOXCRYPTModelTrainer()

print("Testing data generation...")
try:
    datasets = trainer.generate_synthetic_data(n_samples=100)
    print("Data generation successful")
    
    # Check text_fraud dataset
    text_dataset = datasets['text_fraud']
    print(f"Text dataset shape: {text_dataset.shape}")
    print(f"Text dataset columns: {text_dataset.columns.tolist()}")
    print(f"Text dataset dtypes: {text_dataset.dtypes.tolist()}")
    
    # Check if there are any non-numeric columns
    non_numeric = text_dataset.select_dtypes(exclude=['number'])
    print(f"Non-numeric columns: {non_numeric.columns.tolist()}")
    
    print("Data generation test completed successfully!")
    
except Exception as e:
    print(f"Error in data generation: {e}")
    import traceback
    traceback.print_exc()

