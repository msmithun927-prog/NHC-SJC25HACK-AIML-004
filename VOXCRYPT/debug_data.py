#!/usr/bin/env python3
"""
Debug script to check dataset contents
"""

import sys
sys.path.append('src')

from model_trainer import VOXCRYPTModelTrainer

# Initialize trainer
trainer = VOXCRYPTModelTrainer()

# Generate small dataset
datasets = trainer.generate_synthetic_data(n_samples=100)

# Check text_fraud dataset
print("Text fraud dataset columns:")
print(datasets['text_fraud'].columns.tolist())
print("\nText fraud dataset dtypes:")
print(datasets['text_fraud'].dtypes)
print("\nText fraud dataset head:")
print(datasets['text_fraud'].head())

# Check if there are any non-numeric columns
print("\nNon-numeric columns in text_fraud:")
for col in datasets['text_fraud'].columns:
    if datasets['text_fraud'][col].dtype == 'object':
        print(f"  {col}: {datasets['text_fraud'][col].dtype}")
        print(f"    Sample values: {datasets['text_fraud'][col].head().tolist()}")
