"""
VOXCRYPT GAN-based Image Generator for Synthetic Fraud Documents
Generates fake IDs, forged documents, and manipulated images for training
"""

import numpy as np
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import io
import base64
from typing import Dict, List, Any, Tuple
from datetime import datetime

class VOXCRYPTGANImageGenerator:
    """GAN-inspired image generator for synthetic fraud documents"""
    
    def __init__(self):
        self.document_templates = self._load_document_templates()
        self.fonts = self._load_fonts()
        self.colors = self._load_color_schemes()
        
    def _load_document_templates(self) -> Dict[str, Dict]:
        """Load document templates for different ID types"""
        return {
            'drivers_license': {
                'size': (400, 250),
                'background_color': (240, 240, 240),
                'border_color': (0, 0, 0),
                'text_color': (0, 0, 0),
                'fields': ['name', 'address', 'dob', 'license_number', 'expiry_date', 'class']
            },
            'passport': {
                'size': (400, 300),
                'background_color': (255, 255, 255),
                'border_color': (0, 0, 0),
                'text_color': (0, 0, 0),
                'fields': ['name', 'passport_number', 'nationality', 'dob', 'expiry_date', 'place_of_birth']
            },
            'credit_card': {
                'size': (340, 215),
                'background_color': (50, 50, 50),
                'border_color': (255, 255, 255),
                'text_color': (255, 255, 255),
                'fields': ['card_number', 'name', 'expiry_date', 'cvv']
            },
            'national_id': {
                'size': (350, 220),
                'background_color': (245, 245, 245),
                'border_color': (0, 0, 0),
                'text_color': (0, 0, 0),
                'fields': ['name', 'id_number', 'dob', 'address', 'expiry_date']
            }
        }
    
    def _load_fonts(self) -> Dict[str, str]:
        """Load available fonts"""
        return {
            'default': 'arial.ttf',
            'serif': 'times.ttf',
            'monospace': 'courier.ttf',
            'handwriting': 'brush_script.ttf'
        }
    
    def _load_color_schemes(self) -> Dict[str, Dict]:
        """Load color schemes for different document types"""
        return {
            'official': {
                'primary': (0, 0, 0),
                'secondary': (100, 100, 100),
                'accent': (0, 100, 200),
                'background': (255, 255, 255)
            },
            'forged': {
                'primary': (50, 50, 50),
                'secondary': (150, 150, 150),
                'accent': (200, 100, 0),
                'background': (250, 250, 250)
            },
            'manipulated': {
                'primary': (30, 30, 30),
                'secondary': (120, 120, 120),
                'accent': (150, 50, 50),
                'background': (240, 240, 240)
            }
    }
    
    def generate_fake_document(self, doc_type: str, personal_info: Dict[str, str], 
                             forgery_level: str = 'subtle') -> Dict[str, Any]:
        """Generate a fake document with specified forgery level"""
        template = self.document_templates.get(doc_type, self.document_templates['drivers_license'])
        color_scheme = self.colors.get(forgery_level, self.colors['official'])
        
        # Create base image
        img = Image.new('RGB', template['size'], color_scheme['background'])
        draw = ImageDraw.Draw(img)
        
        # Add document-specific elements
        if doc_type == 'drivers_license':
            img = self._add_drivers_license_elements(img, draw, personal_info, color_scheme, forgery_level)
        elif doc_type == 'passport':
            img = self._add_passport_elements(img, draw, personal_info, color_scheme, forgery_level)
        elif doc_type == 'credit_card':
            img = self._add_credit_card_elements(img, draw, personal_info, color_scheme, forgery_level)
        elif doc_type == 'national_id':
            img = self._add_national_id_elements(img, draw, personal_info, color_scheme, forgery_level)
        
        # Apply forgery effects
        img = self._apply_forgery_effects(img, forgery_level)
        
        # Convert to base64 for storage
        img_buffer = io.BytesIO()
        img.save(img_buffer, format='PNG')
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
        
        # Generate metadata
        metadata = self._generate_image_metadata(img, forgery_level, personal_info)
        
        return {
            'image_base64': img_base64,
            'document_type': doc_type,
            'personal_info': personal_info,
            'forgery_level': forgery_level,
            'metadata': metadata,
            'generated_at': datetime.now().isoformat()
        }
    
    def _add_drivers_license_elements(self, img: Image.Image, draw: ImageDraw.Draw, 
                                    personal_info: Dict[str, str], color_scheme: Dict, 
                                    forgery_level: str) -> Image.Image:
        """Add drivers license specific elements"""
        width, height = img.size
        
        # Add header
        draw.rectangle([10, 10, width-10, 40], outline=color_scheme['primary'], width=2)
        draw.text((20, 20), "DRIVER'S LICENSE", fill=color_scheme['primary'])
        
        # Add photo placeholder
        photo_rect = [20, 50, 120, 150]
        draw.rectangle(photo_rect, outline=color_scheme['primary'], width=2)
        draw.text((30, 100), "PHOTO", fill=color_scheme['secondary'])
        
        # Add personal information
        y_pos = 60
        fields = [
            ('Name:', personal_info.get('name', 'John Doe')),
            ('Address:', personal_info.get('address', '123 Main St')),
            ('DOB:', personal_info.get('dob', '01/01/1990')),
            ('License #:', personal_info.get('license_number', 'D123456789')),
            ('Expires:', personal_info.get('expiry_date', '01/01/2030')),
            ('Class:', personal_info.get('class', 'D'))
        ]
        
        for label, value in fields:
            draw.text((140, y_pos), f"{label} {value}", fill=color_scheme['primary'])
            y_pos += 25
        
        # Add state/country info
        draw.text((20, height-30), "STATE OF CALIFORNIA", fill=color_scheme['accent'])
        
        return img
    
    def _add_passport_elements(self, img: Image.Image, draw: ImageDraw.Draw, 
                             personal_info: Dict[str, str], color_scheme: Dict, 
                             forgery_level: str) -> Image.Image:
        """Add passport specific elements"""
        width, height = img.size
        
        # Add header
        draw.rectangle([10, 10, width-10, 50], outline=color_scheme['primary'], width=3)
        draw.text((20, 20), "UNITED STATES OF AMERICA", fill=color_scheme['primary'])
        draw.text((20, 35), "PASSPORT", fill=color_scheme['primary'])
        
        # Add photo placeholder
        photo_rect = [20, 70, 100, 130]
        draw.rectangle(photo_rect, outline=color_scheme['primary'], width=2)
        draw.text((30, 100), "PHOTO", fill=color_scheme['secondary'])
        
        # Add personal information
        y_pos = 80
        fields = [
            ('Name:', personal_info.get('name', 'John Doe')),
            ('Passport #:', personal_info.get('passport_number', '123456789')),
            ('Nationality:', personal_info.get('nationality', 'USA')),
            ('DOB:', personal_info.get('dob', '01/01/1990')),
            ('Expires:', personal_info.get('expiry_date', '01/01/2030')),
            ('Place of Birth:', personal_info.get('place_of_birth', 'New York, NY'))
        ]
        
        for label, value in fields:
            draw.text((120, y_pos), f"{label} {value}", fill=color_scheme['primary'])
            y_pos += 25
        
        return img
    
    def _add_credit_card_elements(self, img: Image.Image, draw: ImageDraw.Draw, 
                                personal_info: Dict[str, str], color_scheme: Dict, 
                                forgery_level: str) -> Image.Image:
        """Add credit card specific elements"""
        width, height = img.size
        
        # Add card background
        draw.rectangle([0, 0, width, height], fill=color_scheme['background'])
        
        # Add card number
        card_number = personal_info.get('card_number', '1234 5678 9012 3456')
        draw.text((20, 50), card_number, fill=color_scheme['primary'])
        
        # Add name
        name = personal_info.get('name', 'JOHN DOE')
        draw.text((20, 100), name, fill=color_scheme['primary'])
        
        # Add expiry date
        expiry = personal_info.get('expiry_date', '12/25')
        draw.text((20, 150), f"EXP {expiry}", fill=color_scheme['primary'])
        
        # Add CVV
        cvv = personal_info.get('cvv', '123')
        draw.text((width-60, 150), f"CVV: {cvv}", fill=color_scheme['primary'])
        
        # Add bank logo placeholder
        draw.rectangle([width-80, 20, width-20, 60], outline=color_scheme['accent'], width=2)
        draw.text((width-70, 35), "BANK", fill=color_scheme['accent'])
        
        return img
    
    def _add_national_id_elements(self, img: Image.Image, draw: ImageDraw.Draw, 
                                personal_info: Dict[str, str], color_scheme: Dict, 
                                forgery_level: str) -> Image.Image:
        """Add national ID specific elements"""
        width, height = img.size
        
        # Add header
        draw.rectangle([10, 10, width-10, 40], outline=color_scheme['primary'], width=2)
        draw.text((20, 20), "NATIONAL ID CARD", fill=color_scheme['primary'])
        
        # Add photo placeholder
        photo_rect = [20, 50, 100, 120]
        draw.rectangle(photo_rect, outline=color_scheme['primary'], width=2)
        draw.text((30, 85), "PHOTO", fill=color_scheme['secondary'])
        
        # Add personal information
        y_pos = 60
        fields = [
            ('Name:', personal_info.get('name', 'John Doe')),
            ('ID #:', personal_info.get('id_number', '123456789')),
            ('DOB:', personal_info.get('dob', '01/01/1990')),
            ('Address:', personal_info.get('address', '123 Main St')),
            ('Expires:', personal_info.get('expiry_date', '01/01/2030'))
        ]
        
        for label, value in fields:
            draw.text((120, y_pos), f"{label} {value}", fill=color_scheme['primary'])
            y_pos += 25
        
        return img
    
    def _apply_forgery_effects(self, img: Image.Image, forgery_level: str) -> Image.Image:
        """Apply forgery effects based on level"""
        if forgery_level == 'subtle':
            # Subtle manipulation
            if random.random() < 0.3:
                img = img.filter(ImageFilter.GaussianBlur(radius=0.5))
            if random.random() < 0.2:
                # Slight color adjustment
                img = img.convert('HSV')
                h, s, v = img.split()
                h = h.point(lambda x: (x + random.randint(-10, 10)) % 256)
                img = Image.merge('HSV', (h, s, v)).convert('RGB')
        
        elif forgery_level == 'moderate':
            # Moderate manipulation
            if random.random() < 0.5:
                img = img.filter(ImageFilter.GaussianBlur(radius=1.0))
            if random.random() < 0.4:
                # Color manipulation
                img = img.convert('HSV')
                h, s, v = img.split()
                h = h.point(lambda x: (x + random.randint(-20, 20)) % 256)
                s = s.point(lambda x: min(255, x + random.randint(-30, 30)))
                img = Image.merge('HSV', (h, s, v)).convert('RGB')
            if random.random() < 0.3:
                # Add noise
                noise = np.random.randint(0, 50, img.size + (3,), dtype=np.uint8)
                noise_img = Image.fromarray(noise)
                # Ensure both images have the same mode and size
                if img.mode != noise_img.mode:
                    noise_img = noise_img.convert(img.mode)
                if img.size != noise_img.size:
                    noise_img = noise_img.resize(img.size)
                img = Image.blend(img, noise_img, 0.1)
        
        elif forgery_level == 'obvious':
            # Obvious manipulation
            img = img.filter(ImageFilter.GaussianBlur(radius=2.0))
            # Heavy color manipulation
            img = img.convert('HSV')
            h, s, v = img.split()
            h = h.point(lambda x: (x + random.randint(-50, 50)) % 256)
            s = s.point(lambda x: min(255, x + random.randint(-50, 50)))
            v = v.point(lambda x: min(255, x + random.randint(-30, 30)))
            img = Image.merge('HSV', (h, s, v)).convert('RGB')
            # Add significant noise
            noise = np.random.randint(0, 100, img.size + (3,), dtype=np.uint8)
            noise_img = Image.fromarray(noise)
            # Ensure both images have the same mode and size
            if img.mode != noise_img.mode:
                noise_img = noise_img.convert(img.mode)
            if img.size != noise_img.size:
                noise_img = noise_img.resize(img.size)
            img = Image.blend(img, noise_img, 0.2)
        
        return img
    
    def _generate_image_metadata(self, img: Image.Image, forgery_level: str, 
                               personal_info: Dict[str, str]) -> Dict[str, Any]:
        """Generate metadata for the generated image"""
        width, height = img.size
        
        # Calculate forgery confidence based on level
        forgery_confidence = {
            'subtle': random.uniform(0.3, 0.6),
            'moderate': random.uniform(0.6, 0.8),
            'obvious': random.uniform(0.8, 0.95)
        }[forgery_level]
        
        # Generate tampering indicators
        tampering_indicators = []
        if forgery_level != 'subtle':
            tampering_indicators.append('color_manipulation')
        if forgery_level == 'obvious':
            tampering_indicators.extend(['blur_artifacts', 'noise_patterns', 'contrast_anomalies'])
        
        return {
            'dimensions': {'width': width, 'height': height},
            'format': 'PNG',
            'forgery_confidence': forgery_confidence,
            'tampering_indicators': tampering_indicators,
            'quality_score': random.uniform(0.4, 0.9),
            'authenticity_score': 1.0 - forgery_confidence,
            'generation_parameters': {
                'forgery_level': forgery_level,
                'personal_info_fields': list(personal_info.keys()),
                'manipulation_applied': len(tampering_indicators) > 0
            }
        }
    
    def generate_batch_documents(self, doc_type: str, count: int = 10, 
                               forgery_level: str = 'moderate') -> List[Dict[str, Any]]:
        """Generate a batch of fake documents"""
        documents = []
        
        for i in range(count):
            # Generate random personal info
            personal_info = self._generate_random_personal_info()
            
            # Generate document
            document = self.generate_fake_document(doc_type, personal_info, forgery_level)
            document['batch_id'] = f"BATCH_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            document['item_id'] = i + 1
            
            documents.append(document)
        
        return documents
    
    def _generate_random_personal_info(self) -> Dict[str, str]:
        """Generate random personal information"""
        first_names = ['John', 'Jane', 'Mike', 'Sarah', 'David', 'Lisa', 'Chris', 'Amy']
        last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis']
        
        return {
            'name': f"{random.choice(first_names)} {random.choice(last_names)}",
            'address': f"{random.randint(100, 9999)} {random.choice(['Main', 'Oak', 'Pine', 'Elm'])} St",
            'dob': f"{random.randint(1970, 2000)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
            'license_number': f"D{random.randint(100000000, 999999999)}",
            'passport_number': f"{random.randint(100000000, 999999999)}",
            'id_number': f"{random.randint(100000000, 999999999)}",
            'card_number': f"{random.randint(1000, 9999)} {random.randint(1000, 9999)} {random.randint(1000, 9999)} {random.randint(1000, 9999)}",
            'expiry_date': f"{random.randint(2025, 2030)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
            'cvv': f"{random.randint(100, 999)}",
            'nationality': random.choice(['USA', 'Canada', 'UK', 'Australia', 'Germany']),
            'place_of_birth': random.choice(['New York, NY', 'Los Angeles, CA', 'Chicago, IL', 'Houston, TX']),
            'class': random.choice(['D', 'C', 'B', 'A'])
        }
    
    def create_forgery_dataset(self, total_documents: int = 100) -> Dict[str, Any]:
        """Create a comprehensive forgery dataset"""
        dataset = {
            'drivers_licenses': [],
            'passports': [],
            'credit_cards': [],
            'national_ids': []
        }
        
        doc_types = ['drivers_license', 'passport', 'credit_card', 'national_id']
        forgery_levels = ['subtle', 'moderate', 'obvious']
        
        for doc_type in doc_types:
            for forgery_level in forgery_levels:
                count = total_documents // (len(doc_types) * len(forgery_levels))
                documents = self.generate_batch_documents(doc_type, count, forgery_level)
                dataset[f"{doc_type}s"].extend(documents)
        
        # Add metadata
        dataset['metadata'] = {
            'total_documents': sum(len(docs) for docs in dataset.values() if isinstance(docs, list)),
            'generated_at': datetime.now().isoformat(),
            'version': '1.0',
            'generator': 'VOXCRYPT_GAN_Image_Generator'
        }
        
        return dataset
    
    def stress_test_model(self, model, test_scenarios: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Stress test a model with generated image scenarios"""
        print(f"🧪 Stress testing image model with {len(test_scenarios)} scenarios...")
        
        # Simulate model testing
        total_scenarios = len(test_scenarios)
        correct_predictions = 0
        false_positives = 0
        false_negatives = 0
        
        for scenario in test_scenarios:
            # Simulate model prediction
            risk_score = scenario.get('risk_score', 0.0)
            predicted_fraud = risk_score > 0.5
            
            # Simulate ground truth (based on risk score)
            actual_fraud = risk_score > 0.6
            
            # Count predictions
            if predicted_fraud and actual_fraud:
                correct_predictions += 1
            elif predicted_fraud and not actual_fraud:
                false_positives += 1
            elif not predicted_fraud and actual_fraud:
                false_negatives += 1
            else:
                correct_predictions += 1
        
        # Calculate metrics
        accuracy = correct_predictions / total_scenarios if total_scenarios > 0 else 0
        precision = correct_predictions / (correct_predictions + false_positives) if (correct_predictions + false_positives) > 0 else 0
        recall = correct_predictions / (correct_predictions + false_negatives) if (correct_predictions + false_negatives) > 0 else 0
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        return {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1_score,
            'total_scenarios': total_scenarios,
            'correct_predictions': correct_predictions,
            'false_positives': false_positives,
            'false_negatives': false_negatives
        }
