"""
Real-time Threat Intelligence System for VOXCRYPT
Global threat monitoring and intelligence gathering
"""

import requests
import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any
import numpy as np
import hashlib

class ThreatIntelligenceSystem:
    """
    Real-time threat intelligence and monitoring system
    """
    
    def __init__(self):
        self.threat_feeds = []
        self.active_threats = []
        self.threat_patterns = {}
        self.intelligence_sources = {
            'internal': 'VOXCRYPT Internal Analysis',
            'external': 'External Threat Feeds',
            'community': 'Security Community Reports',
            'government': 'Government Threat Bulletins'
        }
        
        # Initialize threat patterns
        self._initialize_threat_patterns()
        
        # Initialize some default threat feeds
        self._initialize_threat_feeds()
    
    def _initialize_threat_patterns(self):
        """
        Initialize known threat patterns
        """
        self.threat_patterns = {
            'phishing': {
                'indicators': ['urgent', 'verify', 'suspended', 'immediate'],
                'patterns': ['urgent.*verify', 'click.*here', 'verify.*account'],
                'severity': 'High'
            },
            'social_engineering': {
                'indicators': ['authority', 'trust', 'familiar', 'help'],
                'patterns': ['bank.*calling', 'police.*investigation', 'help.*urgent'],
                'severity': 'Medium'
            },
            'financial_fraud': {
                'indicators': ['transfer', 'payment', 'refund', 'cvv', 'pin'],
                'patterns': ['send.*money', 'wire.*transfer', 'card.*number'],
                'severity': 'Critical'
            },
            'identity_theft': {
                'indicators': ['ssn', 'social', 'security', 'personal', 'identity'],
                'patterns': ['ssn.*number', 'social.*security', 'personal.*info'],
                'severity': 'High'
            },
            'voice_spoofing': {
                'indicators': ['voice', 'call', 'speak', 'audio'],
                'patterns': ['voice.*verification', 'speak.*now', 'call.*back'],
                'severity': 'Medium'
            },
            'deepfake': {
                'indicators': ['video', 'image', 'photo', 'picture'],
                'patterns': ['video.*call', 'show.*face', 'take.*photo'],
                'severity': 'High'
            }
        }
    
    def add_threat_feed(self, feed_config):
        """
        Add external threat intelligence feed
        """
        feed = {
            'id': feed_config.get('id', hashlib.md5(str(time.time()).encode()).hexdigest()[:8]),
            'name': feed_config.get('name', 'Unknown Feed'),
            'url': feed_config.get('url', ''),
            'api_key': feed_config.get('api_key', ''),
            'type': feed_config.get('type', 'external'),
            'last_update': None,
            'status': 'inactive',
            'threats_received': 0
        }
        
        self.threat_feeds.append(feed)
        return feed['id']
    
    def fetch_threat_intelligence(self, feed_id=None):
        """
        Fetch threat intelligence from feeds
        """
        threats = []
        
        feeds_to_check = [feed for feed in self.threat_feeds if feed_id is None or feed['id'] == feed_id]
        
        for feed in feeds_to_check:
            try:
                if feed['type'] == 'external' and feed['url']:
                    # Simulate external API call
                    threats.extend(self._simulate_external_feed(feed))
                elif feed['type'] == 'internal':
                    threats.extend(self._get_internal_threats())
                elif feed['type'] == 'community':
                    threats.extend(self._get_community_threats())
                elif feed['type'] == 'government':
                    threats.extend(self._get_government_threats())
                
                feed['last_update'] = datetime.now().isoformat()
                feed['status'] = 'active'
                feed['threats_received'] += len(threats)
                
            except Exception as e:
                print(f"Error fetching from feed {feed['id']}: {str(e)}")
                feed['status'] = 'error'
        
        # Process and categorize threats
        processed_threats = self._process_threats(threats)
        
        # Update active threats
        self.active_threats.extend(processed_threats)
        
        # Clean old threats
        self._clean_old_threats()
        
        return processed_threats
    
    def _simulate_external_feed(self, feed):
        """
        Simulate external threat feed data
        """
        threats = []
        
        # Simulate different types of threats
        threat_types = ['phishing', 'malware', 'social_engineering', 'financial_fraud']
        
        for i in range(np.random.randint(1, 5)):  # 1-4 threats per feed
            threat_type = np.random.choice(threat_types)
            threat = {
                'id': hashlib.md5(f"{feed['id']}_{time.time()}_{i}".encode()).hexdigest()[:12],
                'type': threat_type,
                'severity': np.random.choice(['Low', 'Medium', 'High', 'Critical']),
                'source': feed['name'],
                'description': f"Simulated {threat_type} threat from {feed['name']}",
                'indicators': self._generate_threat_indicators(threat_type),
                'timestamp': datetime.now().isoformat(),
                'confidence': np.random.uniform(0.6, 0.95),
                'affected_systems': ['voxcrypt', 'financial_systems'],
                'mitigation_actions': self._generate_mitigation_actions(threat_type)
            }
            threats.append(threat)
        
        return threats
    
    def _get_internal_threats(self):
        """
        Get internal threat intelligence
        """
        threats = []
        
        # Simulate internal threat detection
        internal_threats = [
            {
                'id': f"internal_{int(time.time())}",
                'type': 'anomalous_behavior',
                'severity': 'Medium',
                'source': 'VOXCRYPT Internal Analysis',
                'description': 'Unusual user behavior pattern detected',
                'indicators': ['unusual_login_time', 'rapid_succession_requests'],
                'timestamp': datetime.now().isoformat(),
                'confidence': 0.85,
                'affected_systems': ['voxcrypt'],
                'mitigation_actions': ['monitor_user_activity', 'require_additional_verification']
            }
        ]
        
        return internal_threats
    
    def _get_community_threats(self):
        """
        Get community-reported threats
        """
        threats = []
        
        # Simulate community threat reports
        community_threats = [
            {
                'id': f"community_{int(time.time())}",
                'type': 'phishing_campaign',
                'severity': 'High',
                'source': 'Security Community',
                'description': 'New phishing campaign targeting financial institutions',
                'indicators': ['urgent_verification_emails', 'fake_bank_websites'],
                'timestamp': datetime.now().isoformat(),
                'confidence': 0.90,
                'affected_systems': ['financial_systems', 'email_systems'],
                'mitigation_actions': ['update_email_filters', 'user_education']
            }
        ]
        
        return threats
    
    def _get_government_threats(self):
        """
        Get government threat bulletins
        """
        threats = []
        
        # Simulate government threat bulletins
        gov_threats = [
            {
                'id': f"gov_{int(time.time())}",
                'type': 'nation_state_attack',
                'severity': 'Critical',
                'source': 'Government Threat Bulletin',
                'description': 'Nation-state actors targeting financial infrastructure',
                'indicators': ['sophisticated_attack_vectors', 'advanced_persistent_threats'],
                'timestamp': datetime.now().isoformat(),
                'confidence': 0.95,
                'affected_systems': ['critical_infrastructure', 'financial_systems'],
                'mitigation_actions': ['enhance_security_posture', 'incident_response_plan']
            }
        ]
        
        return threats
    
    def _generate_threat_indicators(self, threat_type):
        """
        Generate threat indicators based on type
        """
        if threat_type in self.threat_patterns:
            return self.threat_patterns[threat_type]['indicators']
        else:
            return ['unknown_indicator']
    
    def _generate_mitigation_actions(self, threat_type):
        """
        Generate mitigation actions based on threat type
        """
        mitigation_map = {
            'phishing': ['email_filtering', 'user_training', 'url_analysis'],
            'malware': ['antivirus_update', 'system_scan', 'network_monitoring'],
            'social_engineering': ['user_education', 'verification_protocols'],
            'financial_fraud': ['transaction_monitoring', 'fraud_detection', 'account_verification']
        }
        
        return mitigation_map.get(threat_type, ['general_security_measures'])
    
    def _process_threats(self, threats):
        """
        Process and categorize threats
        """
        processed_threats = []
        
        for threat in threats:
            # Add processing metadata
            threat['processed_at'] = datetime.now().isoformat()
            threat['threat_score'] = self._calculate_threat_score(threat)
            threat['priority'] = self._calculate_priority(threat)
            
            # Categorize threat
            threat['category'] = self._categorize_threat(threat)
            
            processed_threats.append(threat)
        
        return processed_threats
    
    def _calculate_threat_score(self, threat):
        """
        Calculate threat score based on various factors
        """
        score = 0.0
        
        # Base score from severity
        severity_scores = {'Low': 0.2, 'Medium': 0.5, 'High': 0.8, 'Critical': 1.0}
        score += severity_scores.get(threat['severity'], 0.5)
        
        # Confidence factor
        score *= threat.get('confidence', 0.5)
        
        # Recency factor (newer threats get higher scores)
        threat_time = datetime.fromisoformat(threat['timestamp'])
        time_diff = (datetime.now() - threat_time).total_seconds() / 3600  # hours
        recency_factor = max(0.1, 1.0 - (time_diff / 24))  # Decay over 24 hours
        score *= recency_factor
        
        return min(score, 1.0)
    
    def _calculate_priority(self, threat):
        """
        Calculate priority based on threat score and other factors
        """
        threat_score = threat['threat_score']
        
        if threat_score >= 0.8:
            return 'Critical'
        elif threat_score >= 0.6:
            return 'High'
        elif threat_score >= 0.4:
            return 'Medium'
        else:
            return 'Low'
    
    def _categorize_threat(self, threat):
        """
        Categorize threat based on type and indicators
        """
        threat_type = threat['type']
        
        if threat_type in ['phishing', 'social_engineering']:
            return 'Social Engineering'
        elif threat_type in ['malware', 'virus']:
            return 'Malware'
        elif threat_type in ['financial_fraud', 'identity_theft']:
            return 'Financial Crime'
        elif threat_type in ['nation_state_attack', 'apt']:
            return 'Advanced Persistent Threat'
        else:
            return 'Other'
    
    def _clean_old_threats(self):
        """
        Remove threats older than 7 days
        """
        cutoff_time = datetime.now() - timedelta(days=7)
        
        self.active_threats = [
            threat for threat in self.active_threats
            if datetime.fromisoformat(threat['timestamp']) > cutoff_time
        ]
    
    def analyze_text_for_threats(self, text):
        """
        Analyze text for threat indicators
        """
        threats_detected = []
        text_lower = text.lower()
        
        for threat_type, pattern_data in self.threat_patterns.items():
            # Check indicators
            indicators_found = []
            for indicator in pattern_data['indicators']:
                if indicator in text_lower:
                    indicators_found.append(indicator)
            
            # Check patterns
            patterns_found = []
            for pattern in pattern_data['patterns']:
                import re
                if re.search(pattern, text_lower):
                    patterns_found.append(pattern)
            
            # If indicators or patterns found, create threat
            if indicators_found or patterns_found:
                threat = {
                    'id': hashlib.md5(f"{text}_{threat_type}_{time.time()}".encode()).hexdigest()[:12],
                    'type': threat_type,
                    'severity': pattern_data['severity'],
                    'source': 'VOXCRYPT Text Analysis',
                    'description': f"Threat indicators detected in text: {threat_type}",
                    'indicators': indicators_found,
                    'patterns': patterns_found,
                    'timestamp': datetime.now().isoformat(),
                    'confidence': min(len(indicators_found) * 0.3 + len(patterns_found) * 0.4, 1.0),
                    'affected_systems': ['voxcrypt'],
                    'mitigation_actions': self._generate_mitigation_actions(threat_type),
                    'text_snippet': text[:100] + '...' if len(text) > 100 else text,
                    'threat_score': min(len(indicators_found) * 0.3 + len(patterns_found) * 0.4, 1.0),
                    'category': self._get_threat_category(threat_type)
                }
                
                threats_detected.append(threat)
                # Add to active threats for summary
                self._add_to_active_threats(threat)
        
        return threats_detected
    
    def _add_to_active_threats(self, threat):
        """
        Add detected threat to active threats list
        """
        # Check if threat already exists (avoid duplicates)
        threat_exists = any(
            existing['id'] == threat['id'] or 
            (existing['type'] == threat['type'] and 
             existing['text_snippet'] == threat['text_snippet'])
            for existing in self.active_threats
        )
        
        if not threat_exists:
            self.active_threats.append(threat)
            # Keep only last 50 threats to prevent memory issues
            if len(self.active_threats) > 50:
                self.active_threats = self.active_threats[-50:]
    
    def _get_threat_category(self, threat_type):
        """
        Get threat category based on threat type
        """
        category_mapping = {
            'phishing': 'Social Engineering',
            'social_engineering': 'Social Engineering',
            'malware': 'Malware',
            'ransomware': 'Malware',
            'data_breach': 'Data Security',
            'insider_threat': 'Internal Security',
            'ddos': 'Network Security',
            'zero_day': 'Vulnerability'
        }
        return category_mapping.get(threat_type, 'Other')
    
    def _initialize_threat_feeds(self):
        """
        Initialize default threat feeds
        """
        self.threat_feeds = [
            {
                'name': 'VOXCRYPT Internal Feed',
                'source': 'internal',
                'status': 'active',
                'last_update': datetime.now().isoformat(),
                'threat_count': 0
            },
            {
                'name': 'CISA Threat Feed',
                'source': 'government',
                'status': 'active',
                'last_update': (datetime.now() - timedelta(hours=2)).isoformat(),
                'threat_count': 15
            },
            {
                'name': 'Community Security Reports',
                'source': 'community',
                'status': 'active',
                'last_update': (datetime.now() - timedelta(hours=1)).isoformat(),
                'threat_count': 8
            },
            {
                'name': 'External Threat Intelligence',
                'source': 'external',
                'status': 'inactive',
                'last_update': (datetime.now() - timedelta(days=1)).isoformat(),
                'threat_count': 0
            }
        ]
    
    def get_threat_intelligence_summary(self):
        """
        Get threat intelligence summary
        """
        # Categorize active threats
        threat_categories = {}
        severity_counts = {'Low': 0, 'Medium': 0, 'High': 0, 'Critical': 0}
        
        for threat in self.active_threats:
            category = threat.get('category', 'Other')
            threat_categories[category] = threat_categories.get(category, 0) + 1
            
            severity = threat.get('severity', 'Low')
            severity_counts[severity] += 1
        
        # Calculate average threat score
        avg_threat_score = np.mean([threat['threat_score'] for threat in self.active_threats]) if self.active_threats else 0
        
        # Get feed status
        active_feeds = len([feed for feed in self.threat_feeds if feed['status'] == 'active'])
        total_feeds = len(self.threat_feeds)
        
        summary = {
            'total_active_threats': len(self.active_threats),
            'threat_categories': threat_categories,
            'severity_distribution': severity_counts,
            'average_threat_score': avg_threat_score,
            'active_feeds': active_feeds,
            'total_feeds': total_feeds,
            'last_update': datetime.now().isoformat(),
            'threat_trend': self._calculate_threat_trend()
        }
        
        return summary
    
    def _calculate_threat_trend(self):
        """
        Calculate threat trend over time
        """
        if len(self.active_threats) < 2:
            return 'stable'
        
        # Group threats by hour
        hourly_threats = {}
        for threat in self.active_threats:
            hour = datetime.fromisoformat(threat['timestamp']).hour
            hourly_threats[hour] = hourly_threats.get(hour, 0) + 1
        
        # Calculate trend
        hours = sorted(hourly_threats.keys())
        if len(hours) < 2:
            return 'stable'
        
        recent_avg = np.mean([hourly_threats[h] for h in hours[-3:]])  # Last 3 hours
        earlier_avg = np.mean([hourly_threats[h] for h in hours[:-3]])  # Earlier hours
        
        if recent_avg > earlier_avg * 1.2:
            return 'increasing'
        elif recent_avg < earlier_avg * 0.8:
            return 'decreasing'
        else:
            return 'stable'
    
    def get_recommended_actions(self):
        """
        Get recommended security actions based on current threats
        """
        actions = []
        
        # Analyze current threat landscape
        high_severity_threats = [t for t in self.active_threats if t['severity'] in ['High', 'Critical']]
        
        if high_severity_threats:
            actions.append({
                'action': 'Increase monitoring frequency',
                'priority': 'High',
                'reason': f"{len(high_severity_threats)} high-severity threats detected"
            })
        
        # Check for specific threat types
        phishing_threats = [t for t in self.active_threats if t['type'] == 'phishing']
        if phishing_threats:
            actions.append({
                'action': 'Update email security filters',
                'priority': 'Medium',
                'reason': f"{len(phishing_threats)} phishing threats detected"
            })
        
        # Check feed status
        inactive_feeds = [f for f in self.threat_feeds if f['status'] != 'active']
        if inactive_feeds:
            actions.append({
                'action': 'Check threat intelligence feeds',
                'priority': 'Low',
                'reason': f"{len(inactive_feeds)} feeds are inactive"
            })
        
        return actions
    
    def export_threat_data(self, format='json'):
        """
        Export threat intelligence data
        """
        if format == 'json':
            return json.dumps({
                'threats': self.active_threats,
                'feeds': self.threat_feeds,
                'summary': self.get_threat_intelligence_summary()
            }, indent=2)
        else:
            raise ValueError(f"Unsupported format: {format}")
