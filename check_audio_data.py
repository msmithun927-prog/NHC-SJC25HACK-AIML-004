#!/usr/bin/env python3
"""
Check audio stress data columns
"""

import sys
sys.path.append('src')

from model_trainer import VOXCRYPTModelTrainer

# Initialize trainer
trainer = VOXCRYPTModelTrainer()

# Generate small dataset
datasets = trainer.generate_synthetic_data(n_samples=100)

# Check audio stress dataset
audio_data = datasets['audio_stress']
print("Audio stress dataset columns:")
print(audio_data.columns.tolist())
print("\nAudio stress dataset dtypes:")
print(audio_data.dtypes)
print("\nAudio stress dataset head:")
print(audio_data.head())

