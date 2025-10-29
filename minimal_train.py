#!/usr/bin/env python3
"""
Minimal training script to isolate the issue
"""

import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
sys.path.append('src')

from model_trainer import VOXCRYPTModelTrainer

# Initialize trainer
trainer = VOXCRYPTModelTrainer()

# Generate small dataset
print("Generating data...")
datasets = trainer.generate_synthetic_data(n_samples=1000)

# Test with text_fraud dataset
dataset = datasets['text_fraud']
target = 'is_fraud'

print(f"Dataset shape: {dataset.shape}")
print(f"Dataset columns: {dataset.columns.tolist()}")

# Prepare features and target
exclude_columns = [target, 'text']
feature_columns = [col for col in dataset.columns if col not in exclude_columns]
X = dataset[feature_columns].select_dtypes(include=[np.number])
y = dataset[target]

print(f"X shape: {X.shape}")
print(f"X columns: {X.columns.tolist()}")

# Split data
print("Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"X_train shape: {X_train.shape}")
print(f"X_train dtypes: {X_train.dtypes.tolist()}")

# Scale features
print("Scaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"X_train_scaled shape: {X_train_scaled.shape}")

# Train model
print("Training model...")
model = RandomForestClassifier(n_estimators=10, random_state=42)
model.fit(X_train_scaled, y_train)

# Evaluate
accuracy = model.score(X_test_scaled, y_test)
print(f"Model accuracy: {accuracy:.3f}")

print("Minimal training completed successfully!")

