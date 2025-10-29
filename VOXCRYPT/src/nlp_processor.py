"""
NLP Processor for VOXCRYPT - Multimodal Banking Fraud Detection
Handles text analysis, sentiment analysis, and XAI keyword analysis
"""

import re
import numpy as np
from typing import Dict, Tuple, List
import warnings
warnings.filterwarnings('ignore')

# Try to import transformers for FinBERT
try:
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    import torch
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    print("Warning: transformers not available. Using fallback sentiment analysis.")

class NLPProcessor:
    def __init__(self):
        """Initialize NLP processor with FinBERT model and risk keywords"""
        self.finbert_model = None
        self.finbert_tokenizer = None
        self.risk_keywords = {
            # High-risk financial keywords
            'urgent': 0.8, 'immediately': 0.7, 'asap': 0.8, 'emergency': 0.9,
            'verify': 0.6, 'confirm': 0.5, 'suspended': 0.9, 'blocked': 0.9,
            'fraud': 1.0, 'scam': 1.0, 'phishing': 1.0, 'hack': 0.9,
            'password': 0.7, 'pin': 0.8, 'ssn': 0.9, 'social security': 0.9,
            'account': 0.6, 'balance': 0.5, 'transfer': 0.7, 'withdraw': 0.6,
            'deposit': 0.5, 'payment': 0.4, 'refund': 0.6, 'charge': 0.5,
            'credit': 0.4, 'debit': 0.4, 'card': 0.5, 'bank': 0.3,
            'wire': 0.8, 'cash': 0.6, 'bitcoin': 0.7, 'crypto': 0.7,
            'investment': 0.5, 'trading': 0.6, 'profit': 0.4, 'loss': 0.5,
            'loan': 0.6, 'debt': 0.7, 'owe': 0.6, 'owe money': 0.8,
            'threat': 0.9, 'legal action': 0.8, 'lawsuit': 0.8, 'court': 0.7,
            'arrest': 0.9, 'police': 0.8, 'fbi': 0.9, 'investigation': 0.8,
            'expire': 0.7, 'expired': 0.7, 'expiring': 0.7, 'deadline': 0.6,
            'limited time': 0.8, 'act now': 0.9, 'don\'t delay': 0.8,
            'click here': 0.7, 'download': 0.6, 'install': 0.5, 'update': 0.4,
            'congratulations': 0.3, 'winner': 0.4, 'prize': 0.5, 'free': 0.3,
            'guaranteed': 0.6, 'risk-free': 0.4, 'no risk': 0.3,
            'exclusive': 0.5, 'special offer': 0.4, 'limited': 0.5,
            'call now': 0.8, 'text now': 0.7, 'reply': 0.6, 'respond': 0.6
        }
        
        # Initialize FinBERT if available
        self._initialize_finbert()
    
    def _initialize_finbert(self):
        """Initialize FinBERT model for financial sentiment analysis"""
        if not TRANSFORMERS_AVAILABLE:
            return
        
        try:
            model_name = "ProsusAI/finbert"
            print("Loading FinBERT model...")
            self.finbert_tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.finbert_model = AutoModelForSequenceClassification.from_pretrained(model_name)
            
            # Set device
            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
            self.finbert_model.to(device)
            self.finbert_model.eval()
            print(f"FinBERT loaded successfully on {device}")
            
        except Exception as e:
            print(f"Error loading FinBERT: {e}")
            self.finbert_model = None
            self.finbert_tokenizer = None
    
    def get_text_embedding(self, text: str) -> np.ndarray:
        """
        Extract text embedding using FinBERT for financial sentiment analysis
        Returns: 3D numpy array [positive, negative, neutral] probabilities
        """
        if not TRANSFORMERS_AVAILABLE or self.finbert_model is None:
            return self._fallback_sentiment_analysis(text)
        
        try:
            # Tokenize input
            inputs = self.finbert_tokenizer(
                text, 
                return_tensors="pt", 
                truncation=True, 
                padding=True, 
                max_length=512
            )
            
            # Move to same device as model
            device = next(self.finbert_model.parameters()).device
            inputs = {k: v.to(device) for k, v in inputs.items()}
            
            # Get predictions
            with torch.no_grad():
                outputs = self.finbert_model(**inputs)
                logits = outputs.logits
            
            # Convert to probabilities
            probabilities = torch.softmax(logits, dim=-1)
            sentiment_probs = probabilities.cpu().numpy()[0]
            
            return sentiment_probs
            
        except Exception as e:
            print(f"Error in FinBERT processing: {e}")
            return self._fallback_sentiment_analysis(text)
    
    def _fallback_sentiment_analysis(self, text: str) -> np.ndarray:
        """Fallback sentiment analysis when FinBERT is not available"""
        text_lower = text.lower()
        
        # Simple keyword-based sentiment
        positive_words = ['good', 'great', 'excellent', 'positive', 'happy', 'satisfied', 'success']
        negative_words = ['bad', 'terrible', 'awful', 'negative', 'angry', 'disappointed', 'fail']
        
        pos_count = sum(1 for word in positive_words if word in text_lower)
        neg_count = sum(1 for word in negative_words if word in text_lower)
        
        # Normalize to probabilities
        total = pos_count + neg_count + 1  # +1 for neutral
        if total == 1:
            return np.array([0.33, 0.33, 0.34])  # Equal distribution
        
        positive_prob = pos_count / total
        negative_prob = neg_count / total
        neutral_prob = 1 - positive_prob - negative_prob
        
        return np.array([positive_prob, negative_prob, neutral_prob])
    
    def analyze_text_risk(self, text: str) -> Tuple[float, Dict[str, float]]:
        """
        Analyze text for high-risk keywords and return XAI results
        Returns: (total_risk_score, found_keywords_dict)
        """
        total_risk_score = 0.0
        found_keywords = {}
        
        text_lower = str(text).lower()
        
        for keyword, weight in self.risk_keywords.items():
            if re.search(r'\b' + re.escape(keyword) + r'\b', text_lower):
                total_risk_score += weight
                found_keywords[keyword] = weight
        
        return total_risk_score, found_keywords
    
    def extract_text_features(self, text: str) -> Dict[str, float]:
        """
        Extract comprehensive text features for fraud detection
        """
        # Get sentiment analysis
        sentiment_probs = self.get_text_embedding(text)
        
        # Get keyword risk analysis
        risk_score, found_keywords = self.analyze_text_risk(text)
        
        # Basic text statistics
        word_count = len(text.split())
        char_count = len(text)
        avg_word_length = char_count / max(word_count, 1)
        
        # Exclamation and question marks (urgency indicators)
        exclamation_count = text.count('!')
        question_count = text.count('?')
        urgency_ratio = (exclamation_count + question_count) / max(word_count, 1)
        
        # All caps ratio (shouting indicator)
        caps_count = sum(1 for c in text if c.isupper())
        caps_ratio = caps_count / max(char_count, 1)
        
        return {
            'sentiment_positive': float(sentiment_probs[0]),
            'sentiment_negative': float(sentiment_probs[1]),
            'sentiment_neutral': float(sentiment_probs[2]),
            'keyword_risk_score': float(risk_score),
            'found_keywords_count': len(found_keywords),
            'word_count': word_count,
            'avg_word_length': avg_word_length,
            'urgency_ratio': urgency_ratio,
            'caps_ratio': caps_ratio,
            'found_keywords': found_keywords
        }
    
    def get_text_analysis_summary(self, text: str) -> Dict:
        """
        Get comprehensive text analysis summary for display
        """
        features = self.extract_text_features(text)
        risk_score, found_keywords = self.analyze_text_risk(text)
        
        # Determine risk level
        if risk_score >= 3.0:
            risk_level = "HIGH"
        elif risk_score >= 1.5:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"
        
        return {
            'risk_score': risk_score,
            'risk_level': risk_level,
            'found_keywords': found_keywords,
            'sentiment_analysis': {
                'positive': features['sentiment_positive'],
                'negative': features['sentiment_negative'],
                'neutral': features['sentiment_neutral']
            },
            'text_stats': {
                'word_count': features['word_count'],
                'avg_word_length': features['avg_word_length'],
                'urgency_ratio': features['urgency_ratio'],
                'caps_ratio': features['caps_ratio']
            }
        }
