#!/usr/bin/env python3
"""
Debug the model trainer step by step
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
datasets = trainer.generate_synthetic_data(n_samples=100)

# Test the training logic for text_fraud
print("\nTesting text_fraud training logic:")
dataset = datasets['text_fraud']
target = 'is_fraud'

print(f"Dataset columns: {dataset.columns.tolist()}")
print(f"Dataset dtypes: {dataset.dtypes.tolist()}")

# Prepare features and target
exclude_columns = [target, 'text']
feature_columns = [col for col in dataset.columns if col not in exclude_columns]
print(f"Exclude columns: {exclude_columns}")
print(f"Feature columns: {feature_columns}")

X = dataset[feature_columns].select_dtypes(include=[np.number])
y = dataset[target]

print(f"X shape: {X.shape}")
print(f"X columns: {X.columns.tolist()}")
print(f"X dtypes: {X.dtypes.tolist()}")
print(f"y shape: {y.shape}")
print(f"y dtype: {y.dtype}")

# Check if X contains any non-numeric data
print(f"\nX contains non-numeric data: {X.select_dtypes(exclude=[np.number]).shape[1] > 0}")

# Try to convert to numpy array
try:
    X_array = X.values
    print(f"X converted to numpy array successfully: {X_array.shape}")
except Exception as e:
    print(f"Error converting X to numpy array: {e}")

print("Debug completed!")

