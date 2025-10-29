#!/usr/bin/env python3
"""
Simple debug script
"""

import sys
import numpy as np
import pandas as pd
sys.path.append('src')

from model_trainer import VOXCRYPTModelTrainer

# Initialize trainer
trainer = VOXCRYPTModelTrainer()

# Generate small dataset
print("Generating data...")
datasets = trainer.generate_synthetic_data(n_samples=10)

# Check text_fraud dataset
print("Text fraud dataset columns:")
print(datasets['text_fraud'].columns.tolist())

print("Text fraud dataset dtypes:")
print(datasets['text_fraud'].dtypes)

# Test the feature selection logic
print("\nTesting feature selection:")
exclude_columns = ['is_fraud', 'text']
feature_columns = [col for col in datasets['text_fraud'].columns if col not in exclude_columns]
print(f"Feature columns: {feature_columns}")

X = datasets['text_fraud'][feature_columns].select_dtypes(include=[np.number])
print(f"X shape: {X.shape}")
print(f"X columns: {X.columns.tolist()}")
print(f"X dtypes: {X.dtypes}")

print("Debug completed!")

