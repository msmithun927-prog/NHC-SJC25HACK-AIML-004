"""
Generate sample master_log.csv for VOXCRYPT
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

def generate_sample_data(n_samples=1000):
    """Generate realistic banking transaction data"""
    
    print(f"Generating {n_samples} sample banking transactions...")
    
    data = []
    
    for i in range(n_samples):
        # Generate transaction metadata
        transaction_id = f"TXN_{i:06d}"
        timestamp = datetime.now() - timedelta(days=random.randint(0, 365))
        amount = random.uniform(10, 50000)
        account_id = f"ACC_{random.randint(100000, 999999)}"
        
        # Determine if this is fraud (30% fraud rate)
        is_fraud = random.random() < 0.3
        
        # Generate text data
        if is_fraud:
            text_data = generate_fraud_text()
            fraud_type = random.choice([
                "phishing", "identity_theft", "account_takeover", 
                "synthetic_identity", "money_laundering", "card_fraud"
            ])
            risk_score = random.uniform(0.6, 0.95)
        else:
            text_data = generate_legitimate_text()
            fraud_type = "legitimate"
            risk_score = random.uniform(0.1, 0.4)
        
        # Generate location and device data
        location = f"{random.choice(['NY', 'CA', 'TX', 'FL', 'IL'])}_{random.randint(10000, 99999)}"
        device_type = random.choice(['mobile', 'desktop', 'tablet'])
        ip_address = f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}"
        
        # Generate audio features
        audio_duration = random.uniform(5, 120)
        audio_quality = random.uniform(0.6, 1.0)
        voice_clarity = random.uniform(0.5, 1.0)
        background_noise = random.uniform(0.0, 0.5)
        
        if is_fraud:
            stress_level = random.uniform(0.6, 1.0)
            speech_rate = random.uniform(150, 250)
            pitch_variation = random.uniform(0.4, 1.0)
            pause_frequency = random.uniform(0.3, 1.0)
        else:
            stress_level = random.uniform(0.0, 0.4)
            speech_rate = random.uniform(120, 180)
            pitch_variation = random.uniform(0.1, 0.3)
            pause_frequency = random.uniform(0.1, 0.3)
        
        # Generate image features
        image_quality = random.uniform(0.5, 1.0)
        brightness = random.uniform(0.3, 0.8)
        contrast = random.uniform(0.2, 0.9)
        sharpness = random.uniform(0.4, 1.0)
        
        if is_fraud:
            blur_score = random.uniform(0.1, 0.6)
            noise_level = random.uniform(0.3, 1.0)
            tampering_score = random.uniform(0.4, 1.0)
            face_detection_confidence = random.uniform(0.2, 0.7)
        else:
            blur_score = random.uniform(0.6, 1.0)
            noise_level = random.uniform(0.0, 0.3)
            tampering_score = random.uniform(0.0, 0.3)
            face_detection_confidence = random.uniform(0.7, 1.0)
        
        # Create sample
        sample = {
            'transaction_id': transaction_id,
            'timestamp': timestamp.isoformat(),
            'amount': round(amount, 2),
            'account_id': account_id,
            'text_data': text_data,
            'is_fraud': int(is_fraud),
            'fraud_type': fraud_type,
            'risk_score': round(risk_score, 3),
            'location': location,
            'device_type': device_type,
            'ip_address': ip_address,
            'user_agent': random.choice([
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15'
            ]),
            # Audio features
            'audio_duration': round(audio_duration, 2),
            'audio_quality': round(audio_quality, 3),
            'voice_clarity': round(voice_clarity, 3),
            'background_noise': round(background_noise, 3),
            'stress_level': round(stress_level, 3),
            'speech_rate': round(speech_rate, 1),
            'pitch_variation': round(pitch_variation, 3),
            'pause_frequency': round(pause_frequency, 3),
            # Image features
            'image_quality': round(image_quality, 3),
            'brightness': round(brightness, 3),
            'contrast': round(contrast, 3),
            'sharpness': round(sharpness, 3),
            'blur_score': round(blur_score, 3),
            'noise_level': round(noise_level, 3),
            'tampering_score': round(tampering_score, 3),
            'face_detection_confidence': round(face_detection_confidence, 3)
        }
        
        data.append(sample)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Save to CSV
    output_path = '../data/master_log.csv'
    df.to_csv(output_path, index=False)
    
    print(f"Sample data saved to {output_path}")
    print(f"Generated {len(df)} samples")
    print(f"Fraud rate: {df['is_fraud'].mean():.2%}")
    print(f"Fraud types distribution:")
    print(df['fraud_type'].value_counts())
    
    return df

def generate_fraud_text():
    """Generate fraudulent text patterns"""
    fraud_templates = [
        "URGENT: Your account has been suspended. Click here to verify immediately or it will be closed.",
        "Congratulations! You've won $10,000! Click this link to claim your prize now.",
        "Your account needs immediate verification. Please update your personal information ASAP.",
        "Security alert: Unusual activity detected. Verify your identity by clicking here.",
        "Free money offer! No cost to you. Wire transfer required immediately.",
        "Your account will be frozen in 24 hours unless you verify your details now.",
        "Limited time offer: Get $5000 free. Click here before it expires.",
        "Urgent: Your payment failed. Update your account information immediately.",
        "You've been selected for a special offer. Claim your reward now.",
        "Account verification required. Click here to avoid suspension.",
        "Your account is at risk! Verify immediately to prevent closure.",
        "URGENT: Suspicious activity detected. Click here to secure your account.",
        "You've won a cash prize! Claim your $2,500 reward now.",
        "Account update required: Your information needs verification immediately.",
        "Security breach detected. Click here to verify your identity now."
    ]
    return random.choice(fraud_templates)

def generate_legitimate_text():
    """Generate legitimate text patterns"""
    legitimate_templates = [
        "Thank you for your recent transaction. Your payment has been processed successfully.",
        "Your monthly statement is now available. Please review your account activity.",
        "Security alert: We've detected unusual activity on your account. Please contact us.",
        "Your balance inquiry shows $1,234.56 available funds.",
        "Transaction completed successfully. Reference number: TXN123456789.",
        "Your account statement for the month of December is ready for review.",
        "Payment received: $500.00 from John Doe. Thank you for using our services.",
        "Account update: Your contact information has been successfully updated.",
        "Your loan application has been approved. Congratulations!",
        "Customer service hours: Monday-Friday 9AM-5PM EST. Thank you for choosing us.",
        "Your deposit of $1,000.00 has been processed successfully.",
        "Account balance: $5,432.10. No recent transactions.",
        "Your credit card payment of $250.00 has been received.",
        "Interest earned this month: $12.50. Thank you for banking with us.",
        "Your account is in good standing. No action required."
    ]
    return random.choice(legitimate_templates)

if __name__ == "__main__":
    # Generate sample data
    data = generate_sample_data(1000)
    
    print("\nSample data preview:")
    print(data.head())
    
    print("\nData types:")
    print(data.dtypes)

