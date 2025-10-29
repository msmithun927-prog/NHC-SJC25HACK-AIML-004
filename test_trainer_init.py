#!/usr/bin/env python3
"""
Test model trainer initialization
"""

import sys
sys.path.append('src')

try:
    from model_trainer import VOXCRYPTModelTrainer
    print("Import successful")
    
    trainer = VOXCRYPTModelTrainer()
    print("Trainer initialization successful")
    
    print("Trainer model_configs:")
    for name, config in trainer.model_configs.items():
        print(f"  {name}: {config}")
    
    print("Test completed successfully!")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

