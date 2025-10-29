import requests
import json
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import numpy as np
import re
from collections import Counter

class VOXCRYPTThreatIntelligence:
    """Real-time threat intelligence system for fraud prediction"""
    
    def __init__(self):
        self.threat_feeds = {
            'phishing_keywords': self._get_phishing_keywords(),
            'fraud_patterns': self._get_fraud_patterns(),
            'suspicious_domains': self._get_suspicious_domains(),
            'social_engineering_tactics': self._get_social_engineering_tactics()
        }
        
        self.threat_levels = {
            'low': 0.2,
            'medium': 0.5,
            'high': 0.8,
            'critical': 0.9
        }
    
    def _get_phishing_keywords(self) -> List[str]:
        """Get current phishing keywords and phrases"""
        return [
            'urgent', 'immediate', 'verify', 'suspended', 'expired', 'click here',
            'confirm', 'update', 'security', 'breach', 'unauthorized', 'locked',
            'debit card', 'credit card', 'cvv', 'pin', 'ssn', 'social security',
            'bank account', 'wire transfer', 'bitcoin', 'cryptocurrency',
            'prize', 'winner', 'congratulations', 'free', 'limited time',
            'act now', 'don\'t delay', 'expires soon', 'final notice'
        ]
    
    def _get_fraud_patterns(self) -> List[Dict]:
        """Get known fraud patterns"""
        return [
            {
                'pattern': 'urgent_financial',
                'keywords': ['urgent', 'immediate', 'debit', 'credit', 'cvv'],
                'risk_level': 'high',
                'description': 'Urgent financial information requests'
            },
            {
                'pattern': 'prize_scam',
                'keywords': ['congratulations', 'winner', 'prize', 'claim'],
                'risk_level': 'medium',
                'description': 'Prize or lottery scam attempts'
            },
            {
                'pattern': 'account_suspension',
                'keywords': ['suspended', 'locked', 'verify', 'confirm'],
                'risk_level': 'high',
                'description': 'Fake account suspension threats'
            },
            {
                'pattern': 'crypto_scam',
                'keywords': ['bitcoin', 'cryptocurrency', 'investment', 'profit'],
                'risk_level': 'medium',
                'description': 'Cryptocurrency investment scams'
            }
        ]
    
    def _get_suspicious_domains(self) -> List[str]:
        """Get known suspicious domain patterns"""
        return [
            'bank-security', 'verify-account', 'urgent-update', 'suspended-notice',
            'prize-claim', 'winner-notification', 'crypto-invest', 'free-money'
        ]
    
    def _get_social_engineering_tactics(self) -> List[Dict]:
        """Get social engineering tactics"""
        return [
            {
                'tactic': 'authority_impersonation',
                'indicators': ['bank', 'government', 'police', 'irs', 'fbi'],
                'risk_level': 'high'
            },
            {
                'tactic': 'urgency_creation',
                'indicators': ['urgent', 'immediate', 'act now', 'limited time'],
                'risk_level': 'medium'
            },
            {
                'tactic': 'fear_appeal',
                'indicators': ['suspended', 'locked', 'breach', 'unauthorized'],
                'risk_level': 'high'
            },
            {
                'tactic': 'greed_appeal',
                'indicators': ['prize', 'winner', 'free', 'profit', 'investment'],
                'risk_level': 'medium'
            }
        ]
    
    def analyze_text_threats(self, text: str) -> Dict[str, Any]:
        """Analyze text for threat indicators"""
        if not text:
            return {'threat_score': 0.0, 'threats': [], 'risk_level': 'low'}
        
        text_lower = text.lower()
        threats = []
        threat_score = 0.0
        
        # Check for phishing keywords
        phishing_matches = [kw for kw in self.threat_feeds['phishing_keywords'] 
                           if kw in text_lower]
        
        if phishing_matches:
            threats.append({
                'type': 'phishing_keywords',
                'matches': phishing_matches,
                'count': len(phishing_matches),
                'risk_level': 'high' if len(phishing_matches) > 3 else 'medium'
            })
            threat_score += min(len(phishing_matches) * 0.1, 0.5)
        
        # Check for fraud patterns
        for pattern in self.threat_feeds['fraud_patterns']:
            pattern_matches = [kw for kw in pattern['keywords'] if kw in text_lower]
            if pattern_matches:
                threats.append({
                    'type': 'fraud_pattern',
                    'pattern': pattern['pattern'],
                    'matches': pattern_matches,
                    'description': pattern['description'],
                    'risk_level': pattern['risk_level']
                })
                threat_score += self.threat_levels[pattern['risk_level']] * 0.3
        
        # Check for social engineering tactics
        for tactic in self.threat_feeds['social_engineering_tactics']:
            tactic_matches = [ind for ind in tactic['indicators'] if ind in text_lower]
            if tactic_matches:
                threats.append({
                    'type': 'social_engineering',
                    'tactic': tactic['tactic'],
                    'matches': tactic_matches,
                    'risk_level': tactic['risk_level']
                })
                threat_score += self.threat_levels[tactic['risk_level']] * 0.2
        
        # Check for suspicious patterns
        suspicious_patterns = self._detect_suspicious_patterns(text)
        if suspicious_patterns:
            threats.extend(suspicious_patterns)
            threat_score += 0.2
        
        # Normalize threat score
        threat_score = min(threat_score, 1.0)
        
        # Determine overall risk level
        if threat_score > 0.8:
            risk_level = 'critical'
        elif threat_score > 0.6:
            risk_level = 'high'
        elif threat_score > 0.4:
            risk_level = 'medium'
        else:
            risk_level = 'low'
        
        return {
            'threat_score': threat_score,
            'threats': threats,
            'risk_level': risk_level,
            'threat_count': len(threats),
            'analysis_timestamp': datetime.now().isoformat()
        }
    
    def _detect_suspicious_patterns(self, text: str) -> List[Dict]:
        """Detect suspicious text patterns"""
        patterns = []
        
        # Check for excessive urgency
        urgency_words = ['urgent', 'immediate', 'asap', 'now', 'quickly']
        urgency_count = sum(1 for word in urgency_words if word in text.lower())
        if urgency_count > 2:
            patterns.append({
                'type': 'excessive_urgency',
                'count': urgency_count,
                'risk_level': 'medium',
                'description': 'Excessive use of urgency words'
            })
        
        # Check for financial information requests
        financial_keywords = ['debit', 'credit', 'cvv', 'pin', 'ssn', 'account number']
        financial_count = sum(1 for word in financial_keywords if word in text.lower())
        if financial_count > 0:
            patterns.append({
                'type': 'financial_request',
                'count': financial_count,
                'risk_level': 'high',
                'description': 'Request for financial information'
            })
        
        # Check for suspicious links or domains
        url_pattern = r'https?://[^\s]+'
        urls = re.findall(url_pattern, text)
        suspicious_urls = [url for url in urls if any(domain in url.lower() 
                           for domain in self.threat_feeds['suspicious_domains'])]
        
        if suspicious_urls:
            patterns.append({
                'type': 'suspicious_urls',
                'urls': suspicious_urls,
                'risk_level': 'high',
                'description': 'Suspicious URLs detected'
            })
        
        # Check for grammatical errors (common in phishing)
        grammar_errors = self._detect_grammar_errors(text)
        if grammar_errors > 3:
            patterns.append({
                'type': 'grammar_errors',
                'count': grammar_errors,
                'risk_level': 'medium',
                'description': 'Multiple grammatical errors detected'
            })
        
        return patterns
    
    def _detect_grammar_errors(self, text: str) -> int:
        """Simple grammar error detection"""
        # This is a simplified grammar checker
        # In a real system, you'd use a proper NLP library
        
        errors = 0
        
        # Check for common phishing grammar patterns
        if 'its urgent' in text.lower() and 'it\'s urgent' not in text.lower():
            errors += 1
        
        if 'click here' in text.lower() and 'click here' not in text:
            errors += 1
        
        # Check for excessive capitalization
        caps_ratio = sum(1 for c in text if c.isupper()) / len(text) if text else 0
        if caps_ratio > 0.3:
            errors += 1
        
        # Check for repeated characters
        if re.search(r'(.)\1{3,}', text):
            errors += 1
        
        return errors
    
    def analyze_communication_context(self, context: Dict) -> Dict[str, Any]:
        """Analyze communication context for threats"""
        threats = []
        threat_score = 0.0
        
        # Check sender information
        sender = context.get('sender', '')
        if sender:
            sender_analysis = self._analyze_sender(sender)
            if sender_analysis['suspicious']:
                threats.append(sender_analysis)
                threat_score += 0.3
        
        # Check timing patterns
        timestamp = context.get('timestamp', datetime.now().isoformat())
        time_analysis = self._analyze_timing(timestamp)
        if time_analysis['suspicious']:
            threats.append(time_analysis)
            threat_score += 0.2
        
        # Check location patterns
        location = context.get('location', '')
        if location:
            location_analysis = self._analyze_location(location, context)
            if location_analysis['suspicious']:
                threats.append(location_analysis)
                threat_score += 0.2
        
        # Check communication frequency
        frequency = context.get('communication_frequency', 0)
        if frequency > 10:  # More than 10 communications recently
            threats.append({
                'type': 'high_frequency',
                'count': frequency,
                'risk_level': 'medium',
                'description': 'Unusually high communication frequency'
            })
            threat_score += 0.1
        
        return {
            'threat_score': min(threat_score, 1.0),
            'threats': threats,
            'context_risk_level': self._classify_risk_level(threat_score)
        }
    
    def _analyze_sender(self, sender: str) -> Dict[str, Any]:
        """Analyze sender for suspicious characteristics"""
        suspicious = False
        risk_level = 'low'
        reasons = []
        
        # Check for suspicious email patterns
        if '@' in sender:
            domain = sender.split('@')[1].lower()
            
            # Check for suspicious domains
            if any(susp_domain in domain for susp_domain in self.threat_feeds['suspicious_domains']):
                suspicious = True
                risk_level = 'high'
                reasons.append('Suspicious domain detected')
            
            # Check for typosquatting
            if self._detect_typosquatting(domain):
                suspicious = True
                risk_level = 'medium'
                reasons.append('Possible typosquatting detected')
        
        # Check for suspicious patterns in sender name
        if re.search(r'\d{4,}', sender):  # Many numbers
            suspicious = True
            risk_level = 'medium'
            reasons.append('Suspicious numeric pattern')
        
        return {
            'type': 'sender_analysis',
            'suspicious': suspicious,
            'risk_level': risk_level,
            'reasons': reasons,
            'sender': sender
        }
    
    def _detect_typosquatting(self, domain: str) -> bool:
        """Detect potential typosquatting"""
        # Common legitimate domains
        legitimate_domains = [
            'gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com',
            'bankofamerica.com', 'wellsfargo.com', 'chase.com',
            'paypal.com', 'amazon.com', 'apple.com'
        ]
        
        # Check for common typosquatting patterns
        for legit_domain in legitimate_domains:
            if len(domain) == len(legit_domain):
                # Check for single character differences
                differences = sum(1 for a, b in zip(domain, legit_domain) if a != b)
                if differences == 1:
                    return True
        
        return False
    
    def _analyze_timing(self, timestamp: str) -> Dict[str, Any]:
        """Analyze timing for suspicious patterns"""
        try:
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            hour = dt.hour
            day_of_week = dt.weekday()
            
            suspicious = False
            risk_level = 'low'
            reasons = []
            
            # Check for unusual hours (late night/early morning)
            if hour < 6 or hour > 22:
                suspicious = True
                risk_level = 'medium'
                reasons.append(f'Unusual time: {hour}:00')
            
            # Check for weekend activity (if business communication)
            if day_of_week >= 5:  # Saturday or Sunday
                suspicious = True
                risk_level = 'low'
                reasons.append('Weekend communication')
            
            return {
                'type': 'timing_analysis',
                'suspicious': suspicious,
                'risk_level': risk_level,
                'reasons': reasons,
                'hour': hour,
                'day_of_week': day_of_week
            }
        except:
            return {
                'type': 'timing_analysis',
                'suspicious': False,
                'risk_level': 'low',
                'reasons': [],
                'hour': 12,
                'day_of_week': 0
            }
    
    def _analyze_location(self, location: str, context: Dict) -> Dict[str, Any]:
        """Analyze location for suspicious patterns"""
        suspicious = False
        risk_level = 'low'
        reasons = []
        
        # Check for unusual location patterns
        if location.lower() in ['unknown', 'n/a', '']:
            suspicious = True
            risk_level = 'medium'
            reasons.append('Unknown or missing location')
        
        # Check for location inconsistencies
        previous_locations = context.get('previous_locations', [])
        if previous_locations and location not in previous_locations:
            suspicious = True
            risk_level = 'medium'
            reasons.append('Location change detected')
        
        return {
            'type': 'location_analysis',
            'suspicious': suspicious,
            'risk_level': risk_level,
            'reasons': reasons,
            'location': location
        }
    
    def _classify_risk_level(self, threat_score: float) -> str:
        """Classify risk level based on threat score"""
        if threat_score > 0.8:
            return 'critical'
        elif threat_score > 0.6:
            return 'high'
        elif threat_score > 0.4:
            return 'medium'
        else:
            return 'low'
    
    def get_threat_summary(self) -> Dict[str, Any]:
        """Get summary of current threat landscape"""
        return {
            'total_keywords': len(self.threat_feeds['phishing_keywords']),
            'total_patterns': len(self.threat_feeds['fraud_patterns']),
            'total_domains': len(self.threat_feeds['suspicious_domains']),
            'total_tactics': len(self.threat_feeds['social_engineering_tactics']),
            'last_updated': datetime.now().isoformat(),
            'threat_levels': self.threat_levels
        }
    
    def update_threat_feeds(self, new_data: Dict[str, Any]):
        """Update threat intelligence feeds"""
        if 'phishing_keywords' in new_data:
            self.threat_feeds['phishing_keywords'].extend(new_data['phishing_keywords'])
        
        if 'fraud_patterns' in new_data:
            self.threat_feeds['fraud_patterns'].extend(new_data['fraud_patterns'])
        
        if 'suspicious_domains' in new_data:
            self.threat_feeds['suspicious_domains'].extend(new_data['suspicious_domains'])
        
        # Remove duplicates
        for key in self.threat_feeds:
            if isinstance(self.threat_feeds[key], list):
                self.threat_feeds[key] = list(set(self.threat_feeds[key]))
