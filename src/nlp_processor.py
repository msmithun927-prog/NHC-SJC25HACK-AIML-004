"""
VOXCRYPT NLP Processor - XAI Keyword & Text Analysis
Advanced text analysis for fraud detection with explainable AI
"""

import re
import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

# Hugging Face transformers imports
try:
    import torch
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    print("Warning: Transformers not available. Install with: pip install transformers torch")

class NLPProcessor:
    """
    Advanced NLP processor for banking fraud detection using XAI keyword analysis
    """
    
    def __init__(self):
        # High-risk keywords with associated weights for XAI (Enhanced for better fraud detection)
        self.risk_keywords = {
            # Urgency indicators (HIGH WEIGHT)
            'urgent': 0.60,
            'asap': 0.60,
            'immediately': 0.65,
            'quickly': 0.50,
            'now': 0.40,
            'today': 0.35,
            'emergency': 0.70,
            'critical': 0.65,
            
            # Financial urgency (HIGH WEIGHT)
            'wire': 0.55,
            'transfer': 0.45,
            'send money': 0.60,
            'cash': 0.40,
            'bitcoin': 0.70,
            'cryptocurrency': 0.70,
            'wallet': 0.60,
            'account': 0.30,
            
            # Verification/Account issues (VERY HIGH WEIGHT)
            'verify': 0.50,
            'confirm': 0.45,
            'update': 0.40,
            'suspended': 0.80,
            'blocked': 0.80,
            'frozen': 0.80,
            'closed': 0.70,
            'compromised': 0.75,
            'hacked': 0.80,
            'breach': 0.70,
            
            # Unverified/Unknown sources (MEDIUM-HIGH WEIGHT)
            'unverified': 0.50,
            'unknown': 0.40,
            'stranger': 0.55,
            'foreign': 0.35,
            'cross-border': 0.40,
            'international': 0.30,
            'offshore': 0.60,
            
            # Scam indicators (HIGH WEIGHT)
            'congratulations': 0.60,
            'winner': 0.70,
            'prize': 0.65,
            'free': 0.40,
            'no cost': 0.40,
            'gift': 0.45,
            'reward': 0.45,
            'guaranteed': 0.60,
            'investment': 0.50,
            'opportunity': 0.45,
            
            # Click/URL indicators (HIGH WEIGHT)
            'click': 0.55,
            'link': 0.55,
            'website': 0.40,
            'here': 0.30,
            'below': 0.30,
            'download': 0.50,
            
            # Personal information requests (VERY HIGH WEIGHT)
            'ssn': 0.85,
            'social security': 0.85,
            'personal information': 0.70,
            'password': 0.70,
            'pin': 0.70,
            'account number': 0.60,
            'credentials': 0.75,
            'login': 0.50,
            
            # Time pressure (HIGH WEIGHT)
            'limited time': 0.55,
            'expires': 0.55,
            'deadline': 0.45,
            'last chance': 0.70,
            'final notice': 0.60,
            'time-sensitive': 0.65,
            'act now': 0.60,
            
            # Suspicious amounts (MEDIUM WEIGHT)
            'thousand': 0.25,
            'million': 0.40,
            'large amount': 0.35,
            'big money': 0.35,
            'dollars': 0.20,
            
            # Additional fraud indicators
            'ceo': 0.50,
            'boss': 0.40,
            'manager': 0.30,
            'confidential': 0.60,
            'secret': 0.55,
            'private': 0.40,
            'secure': 0.45,
            'guarantee': 0.50,
            'promise': 0.35,
            'trust': 0.30,
            'love': 0.40,
            'help': 0.25,
            'save': 0.30,
            'protect': 0.35,
            'security': 0.40,
            'breach': 0.70,
            'virus': 0.60,
            'infected': 0.65,
            'malware': 0.70,
            'phishing': 0.80,
            'scam': 0.85,
            'fraud': 0.90,
            'fake': 0.75,
            'illegal': 0.80,
            'unauthorized': 0.75,
            'suspicious': 0.70,
            'alert': 0.60,
            'warning': 0.55,
            'danger': 0.65,
            'risk': 0.50,
            'threat': 0.60,
            'urgent action': 0.80,
            'immediate action': 0.80,
            'act immediately': 0.75,
            'do not delay': 0.70,
            'right now': 0.60,
            'this instant': 0.70,
            'without delay': 0.65,
            'no verification': 0.80,
            'skip verification': 0.75,
            'bypass': 0.70,
            'override': 0.75,
            'exception': 0.60,
            'special case': 0.55,
            'one time': 0.50,
            'limited offer': 0.60,
            'exclusive': 0.45,
            'vip': 0.40,
            'premium': 0.35,
            'elite': 0.40,
            'special': 0.45,
            'unique': 0.40,
            'rare': 0.45,
            'exclusive': 0.50,
            'once in a lifetime': 0.70,
            'never again': 0.60,
            'last opportunity': 0.65,
            'final offer': 0.60,
            'expires soon': 0.55,
            'running out': 0.50,
            'almost gone': 0.55,
            'few left': 0.50,
            'limited supply': 0.55,
            'while supplies last': 0.60,
            'first come first served': 0.55,
            'first come': 0.50,
            'early bird': 0.45,
            'early access': 0.50,
            'pre-order': 0.40,
            'advance': 0.35,
            'priority': 0.40,
            'rush': 0.50,
            'hurry': 0.45,
            'fast': 0.35,
            'speed': 0.40,
            'instant': 0.45,
            'immediate': 0.60,
            'prompt': 0.40,
            'swift': 0.35,
            'rapid': 0.35,
            'quick': 0.40,
            'fast track': 0.50,
            'express': 0.45,
            'overnight': 0.40,
            'same day': 0.45,
            'within hours': 0.50,
            'within minutes': 0.60,
            'right away': 0.55,
            'straight away': 0.50,
            'at once': 0.55,
            'forthwith': 0.50,
            'pronto': 0.45,
            'stat': 0.60,
            'asap': 0.60,
            'pdq': 0.45,
            'double quick': 0.50,
            'lickety-split': 0.40,
            'in a flash': 0.45,
            'in no time': 0.40,
            'before you know it': 0.35,
            'in a jiffy': 0.35,
            'in a trice': 0.35,
            'in a snap': 0.35,
            'in a heartbeat': 0.40,
            'in a second': 0.45,
            'in a moment': 0.40,
            'in a minute': 0.35,
            'in a sec': 0.40,
            'in a mo': 0.35,
            'in a tick': 0.35,
            'in a wink': 0.35,
            'in a twinkling': 0.35,
            'in a flash': 0.40,
            'in a blink': 0.35,
            'in a jiff': 0.35,
            'in a trice': 0.35,
            'in a snap': 0.35,
            'in a heartbeat': 0.40,
            'in a second': 0.45,
            'in a moment': 0.40,
            'in a minute': 0.35,
            'in a sec': 0.40,
            'in a mo': 0.35,
            'in a tick': 0.35,
            'in a wink': 0.35,
            'in a twinkling': 0.35
        }
        
        # FinBERT model initialization
        self.finbert_model = None
        self.finbert_tokenizer = None
        self.device = None
        self._initialize_finbert()
    
    def _initialize_finbert(self):
        """
        Initialize FinBERT model for financial sentiment analysis
        """
        if not TRANSFORMERS_AVAILABLE:
            print("Warning: Transformers not available. FinBERT features will be disabled.")
            return
        
        try:
            # Determine device (CUDA if available, otherwise CPU)
            self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
            print(f"Using device: {self.device}")
            
            # Load FinBERT model and tokenizer
            model_name = "ProsusAI/finbert"
            print(f"Loading FinBERT model: {model_name}")
            
            self.finbert_tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.finbert_model = AutoModelForSequenceClassification.from_pretrained(model_name)
            
            # Move model to appropriate device
            self.finbert_model.to(self.device)
            self.finbert_model.eval()  # Set to evaluation mode
            
            print("FinBERT model loaded successfully!")
            
        except Exception as e:
            print(f"Error loading FinBERT model: {e}")
            print("Falling back to traditional text features only.")
            self.finbert_model = None
            self.finbert_tokenizer = None
    
    def analyze_text_risk(self, text: str) -> Tuple[float, Dict[str, float]]:
        """
        Analyze text for high-risk keywords and return XAI results
        
        Args:
            text (str): Input text to analyze
            
        Returns:
            Tuple[float, Dict[str, float]]: (total_risk_score, found_keywords_dict)
        """
        if not text or pd.isna(text):
            return 0.0, {}
        
        text = str(text).lower()
        found_keywords = {}
        total_risk_score = 0.0
        
        # Scan for risk keywords
        for keyword, weight in self.risk_keywords.items():
            # Use word boundary regex for exact word matching
            pattern = r'\b' + re.escape(keyword) + r'\b'
            matches = re.findall(pattern, text)
            
            if matches:
                # Count occurrences and apply weight
                count = len(matches)
                keyword_score = weight * count
                found_keywords[keyword] = keyword_score
                total_risk_score += keyword_score
        
        # Normalize score to 0-1 range (cap at 1.0)
        total_risk_score = min(total_risk_score, 1.0)
        
        return total_risk_score, found_keywords
    
    def get_text_embedding(self, text: str) -> np.ndarray:
        """
        Extract text embedding using FinBERT for financial sentiment analysis
        
        Args:
            text (str): Input text to analyze
            
        Returns:
            np.ndarray: 3-dimensional array of sentiment probabilities [Positive, Negative, Neutral]
        """
        if not TRANSFORMERS_AVAILABLE or self.finbert_model is None:
            # Fallback to basic sentiment analysis
            return self._fallback_sentiment_analysis(text)
        
        try:
            # Preprocess text
            if not text or pd.isna(text):
                text = ""
            
            text = str(text).strip()
            if len(text) == 0:
                return np.array([0.33, 0.33, 0.34])  # Neutral default
            
            # Tokenize input
            inputs = self.finbert_tokenizer(
                text,
                return_tensors="pt",
                truncation=True,
                padding=True,
                max_length=512
            )
            
            # Move inputs to device
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            
            # Get model predictions
            with torch.no_grad():
                outputs = self.finbert_model(**inputs)
                logits = outputs.logits
            
            # Apply softmax to get probabilities
            probabilities = torch.softmax(logits, dim=-1)
            
            # Convert to numpy array and return
            sentiment_probs = probabilities.cpu().numpy()[0]
            
            # Ensure we have 3 dimensions (Positive, Negative, Neutral)
            if len(sentiment_probs) == 3:
                return sentiment_probs
            elif len(sentiment_probs) == 2:
                # If model only outputs 2 classes, add neutral
                return np.array([sentiment_probs[0], sentiment_probs[1], 0.0])
            else:
                # Fallback for unexpected output dimensions
                return np.array([0.33, 0.33, 0.34])
                
        except Exception as e:
            print(f"Error in FinBERT processing: {e}")
            return self._fallback_sentiment_analysis(text)
    
    def _fallback_sentiment_analysis(self, text: str) -> np.ndarray:
        """
        Fallback sentiment analysis when FinBERT is not available
        
        Args:
            text (str): Input text to analyze
            
        Returns:
            np.ndarray: 3-dimensional array of sentiment probabilities
        """
        if not text or pd.isna(text):
            return np.array([0.33, 0.33, 0.34])
        
        text = str(text).lower()
        
        # Simple keyword-based sentiment analysis
        positive_words = [
            'good', 'great', 'excellent', 'thank', 'appreciate', 'helpful',
            'successful', 'approved', 'completed', 'received', 'available'
        ]
        
        negative_words = [
            'bad', 'terrible', 'urgent', 'problem', 'issue', 'error',
            'suspended', 'blocked', 'frozen', 'failed', 'rejected'
        ]
        
        positive_count = sum(1 for word in positive_words if word in text)
        negative_count = sum(1 for word in negative_words if word in text)
        
        # Calculate probabilities
        total_words = len(text.split())
        if total_words == 0:
            return np.array([0.33, 0.33, 0.34])
        
        positive_prob = min(0.8, positive_count / total_words)
        negative_prob = min(0.8, negative_count / total_words)
        neutral_prob = 1.0 - positive_prob - negative_prob
        
        # Normalize to ensure probabilities sum to 1
        total = positive_prob + negative_prob + neutral_prob
        if total > 0:
            positive_prob /= total
            negative_prob /= total
            neutral_prob /= total
        else:
            positive_prob = negative_prob = neutral_prob = 0.33
        
        return np.array([positive_prob, negative_prob, neutral_prob])
    
    def get_text_analysis_summary(self, text: str) -> Dict[str, any]:
        """
        Get comprehensive text analysis summary for display
        
        Args:
            text (str): Input text to analyze
            
        Returns:
            Dict[str, any]: Complete analysis results
        """
        # Get keyword risk analysis
        risk_score, found_keywords = self.analyze_text_risk(text)
        
        # Get FinBERT sentiment
        sentiment_probs = self.get_text_embedding(text)
        
        # Calculate additional metrics
        text_length = len(text) if text else 0
        word_count = len(text.split()) if text else 0
        
        # Urgency indicators
        urgency_words = ['urgent', 'asap', 'immediately', 'quickly', 'now', 'today']
        urgency_count = sum(1 for word in urgency_words if word.lower() in text.lower())
        
        return {
            'risk_score': risk_score,
            'found_keywords': found_keywords,
            'sentiment_positive': float(sentiment_probs[0]),
            'sentiment_negative': float(sentiment_probs[1]),
            'sentiment_neutral': float(sentiment_probs[2]),
            'text_length': text_length,
            'word_count': word_count,
            'urgency_count': urgency_count,
            'risk_level': self._get_risk_level(risk_score)
        }
    
    def _get_risk_level(self, risk_score: float) -> str:
        """Convert risk score to risk level"""
        if risk_score < 0.3:
            return "LOW"
        elif risk_score < 0.7:
            return "MEDIUM"
        else:
            return "HIGH"

# Example usage and testing
if __name__ == "__main__":
    # Initialize processor
    nlp_processor = NLPProcessor()
    
    # Test texts
    test_texts = [
        "URGENT: Your account has been suspended. Click here to verify immediately or it will be closed.",
        "Thank you for your recent transaction. Your payment has been processed successfully.",
        "Congratulations! You've won $10,000! Click this link to claim your prize now.",
        "Your monthly statement is now available. Please review your account activity.",
        "Free money offer! No cost to you. Wire transfer required immediately."
    ]
    
    print("VOXCRYPT NLP Processor - XAI Keyword Analysis")
    print("=" * 60)
    
    for i, text in enumerate(test_texts, 1):
        print(f"\n{i}. Text: {text}")
        
        # Get analysis
        analysis = nlp_processor.get_text_analysis_summary(text)
        
        print(f"   Risk Score: {analysis['risk_score']:.3f}")
        print(f"   Risk Level: {analysis['risk_level']}")
        print(f"   Found Keywords: {analysis['found_keywords']}")
        print(f"   Sentiment [Pos, Neg, Neu]: [{analysis['sentiment_positive']:.3f}, {analysis['sentiment_negative']:.3f}, {analysis['sentiment_neutral']:.3f}]")
        print("-" * 60)