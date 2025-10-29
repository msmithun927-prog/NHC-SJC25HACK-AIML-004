"""
Advanced Behavioral Biometrics for VOXCRYPT
Implements keystroke dynamics, mouse patterns, and behavioral analysis
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import json
from typing import Dict, List, Tuple
import hashlib

class BehavioralBiometrics:
    """
    Advanced behavioral biometrics analysis
    """
    
    def __init__(self):
        self.user_profiles = {}
        self.behavioral_patterns = {}
        self.anomaly_thresholds = {
            'keystroke_dynamics': 0.3,
            'mouse_patterns': 0.25,
            'typing_rhythm': 0.4,
            'navigation_behavior': 0.35
        }
    
    def analyze_keystroke_dynamics(self, keystroke_data):
        """
        Analyze keystroke dynamics for user identification
        """
        if not keystroke_data:
            return {'score': 0, 'confidence': 0, 'anomalies': []}
        
        # Extract timing features
        features = self._extract_keystroke_features(keystroke_data)
        
        # Calculate behavioral score
        score = self._calculate_keystroke_score(features)
        
        # Detect anomalies
        anomalies = self._detect_keystroke_anomalies(features)
        
        return {
            'score': score,
            'confidence': min(score * 1.2, 1.0),
            'anomalies': anomalies,
            'features': features,
            'analysis_type': 'keystroke_dynamics'
        }
    
    def _extract_keystroke_features(self, keystroke_data):
        """
        Extract features from keystroke data
        """
        features = {}
        
        # Timing features
        if 'timings' in keystroke_data:
            timings = keystroke_data['timings']
            features['avg_dwell_time'] = np.mean(timings)
            features['std_dwell_time'] = np.std(timings)
            features['min_dwell_time'] = np.min(timings)
            features['max_dwell_time'] = np.max(timings)
        
        # Rhythm features
        if 'intervals' in keystroke_data:
            intervals = keystroke_data['intervals']
            features['avg_interval'] = np.mean(intervals)
            features['rhythm_consistency'] = 1.0 - (np.std(intervals) / np.mean(intervals))
            features['typing_speed'] = len(intervals) / (sum(intervals) / 1000)  # WPM
        
        # Pressure features (if available)
        if 'pressure' in keystroke_data:
            pressure = keystroke_data['pressure']
            features['avg_pressure'] = np.mean(pressure)
            features['pressure_variance'] = np.var(pressure)
        
        # Key sequence patterns
        if 'key_sequence' in keystroke_data:
            sequence = keystroke_data['key_sequence']
            features['sequence_length'] = len(sequence)
            features['unique_keys'] = len(set(sequence))
            features['repetition_rate'] = self._calculate_repetition_rate(sequence)
        
        return features
    
    def _calculate_keystroke_score(self, features):
        """
        Calculate behavioral score from keystroke features
        """
        score = 0.0
        
        # Normalize features and calculate score
        if 'rhythm_consistency' in features:
            score += features['rhythm_consistency'] * 0.3
        
        if 'typing_speed' in features:
            # Normalize typing speed (assume 20-100 WPM range)
            normalized_speed = min(max(features['typing_speed'] - 20, 0) / 80, 1)
            score += normalized_speed * 0.2
        
        if 'pressure_variance' in features:
            # Lower variance = more consistent = higher score
            pressure_score = max(0, 1 - features['pressure_variance'])
            score += pressure_score * 0.2
        
        if 'repetition_rate' in features:
            # Lower repetition = more natural = higher score
            repetition_score = max(0, 1 - features['repetition_rate'])
            score += repetition_score * 0.3
        
        return min(score, 1.0)
    
    def _calculate_repetition_rate(self, sequence):
        """
        Calculate repetition rate in key sequence
        """
        if len(sequence) < 2:
            return 0
        
        repetitions = 0
        for i in range(1, len(sequence)):
            if sequence[i] == sequence[i-1]:
                repetitions += 1
        
        return repetitions / (len(sequence) - 1)
    
    def _detect_keystroke_anomalies(self, features):
        """
        Detect anomalies in keystroke patterns
        """
        anomalies = []
        
        # Check for unusual typing speed
        if 'typing_speed' in features:
            if features['typing_speed'] > 120 or features['typing_speed'] < 10:
                anomalies.append({
                    'type': 'Unusual Typing Speed',
                    'severity': 'Medium',
                    'value': features['typing_speed'],
                    'description': f"Typing speed of {features['typing_speed']:.1f} WPM is unusual"
                })
        
        # Check for inconsistent rhythm
        if 'rhythm_consistency' in features:
            if features['rhythm_consistency'] < 0.3:
                anomalies.append({
                    'type': 'Inconsistent Rhythm',
                    'severity': 'High',
                    'value': features['rhythm_consistency'],
                    'description': "Typing rhythm is highly inconsistent"
                })
        
        # Check for excessive repetition
        if 'repetition_rate' in features:
            if features['repetition_rate'] > 0.5:
                anomalies.append({
                    'type': 'Excessive Repetition',
                    'severity': 'Medium',
                    'value': features['repetition_rate'],
                    'description': "High repetition rate detected"
                })
        
        return anomalies
    
    def analyze_mouse_patterns(self, mouse_data):
        """
        Analyze mouse movement patterns
        """
        if not mouse_data:
            return {'score': 0, 'confidence': 0, 'anomalies': []}
        
        features = self._extract_mouse_features(mouse_data)
        score = self._calculate_mouse_score(features)
        anomalies = self._detect_mouse_anomalies(features)
        
        return {
            'score': score,
            'confidence': min(score * 1.1, 1.0),
            'anomalies': anomalies,
            'features': features,
            'analysis_type': 'mouse_patterns'
        }
    
    def _extract_mouse_features(self, mouse_data):
        """
        Extract features from mouse data
        """
        features = {}
        
        if 'movements' in mouse_data:
            movements = mouse_data['movements']
            
            # Calculate movement distances
            distances = []
            for i in range(1, len(movements)):
                dist = np.sqrt(
                    (movements[i]['x'] - movements[i-1]['x'])**2 + 
                    (movements[i]['y'] - movements[i-1]['y'])**2
                )
                distances.append(dist)
            
            features['avg_movement_distance'] = np.mean(distances)
            features['movement_variance'] = np.var(distances)
            features['total_distance'] = sum(distances)
        
        if 'clicks' in mouse_data:
            clicks = mouse_data['clicks']
            features['click_frequency'] = len(clicks)
            features['avg_click_interval'] = np.mean([
                clicks[i]['timestamp'] - clicks[i-1]['timestamp'] 
                for i in range(1, len(clicks))
            ]) if len(clicks) > 1 else 0
        
        if 'scrolls' in mouse_data:
            scrolls = mouse_data['scrolls']
            features['scroll_frequency'] = len(scrolls)
            features['scroll_direction_consistency'] = self._calculate_direction_consistency(scrolls)
        
        return features
    
    def _calculate_direction_consistency(self, scrolls):
        """
        Calculate consistency in scroll direction
        """
        if len(scrolls) < 2:
            return 1.0
        
        directions = [1 if s['delta'] > 0 else -1 for s in scrolls]
        consistency = sum(1 for i in range(1, len(directions)) 
                         if directions[i] == directions[i-1]) / (len(directions) - 1)
        
        return consistency
    
    def _calculate_mouse_score(self, features):
        """
        Calculate behavioral score from mouse features
        """
        score = 0.0
        
        if 'movement_variance' in features:
            # Moderate variance is good (not too rigid, not too random)
            variance_score = 1 - abs(features['movement_variance'] - 0.5) * 2
            score += max(0, variance_score) * 0.4
        
        if 'scroll_direction_consistency' in features:
            score += features['scroll_direction_consistency'] * 0.3
        
        if 'click_frequency' in features and 'avg_click_interval' in features:
            # Check for natural click patterns
            if 0.1 < features['avg_click_interval'] < 5.0:  # Reasonable click intervals
                score += 0.3
        
        return min(score, 1.0)
    
    def _detect_mouse_anomalies(self, features):
        """
        Detect anomalies in mouse patterns
        """
        anomalies = []
        
        # Check for robotic movement patterns
        if 'movement_variance' in features:
            if features['movement_variance'] < 0.1:
                anomalies.append({
                    'type': 'Robotic Movement',
                    'severity': 'High',
                    'value': features['movement_variance'],
                    'description': "Mouse movement appears too mechanical"
                })
        
        # Check for excessive clicking
        if 'click_frequency' in features and 'avg_click_interval' in features:
            if features['avg_click_interval'] < 0.05:  # Less than 50ms between clicks
                anomalies.append({
                    'type': 'Excessive Clicking',
                    'severity': 'Medium',
                    'value': features['avg_click_interval'],
                    'description': "Clicking pattern appears automated"
                })
        
        return anomalies
    
    def analyze_navigation_behavior(self, navigation_data):
        """
        Analyze user navigation patterns
        """
        if not navigation_data:
            return {'score': 0, 'confidence': 0, 'anomalies': []}
        
        features = self._extract_navigation_features(navigation_data)
        score = self._calculate_navigation_score(features)
        anomalies = self._detect_navigation_anomalies(features)
        
        return {
            'score': score,
            'confidence': min(score * 1.15, 1.0),
            'anomalies': anomalies,
            'features': features,
            'analysis_type': 'navigation_behavior'
        }
    
    def _extract_navigation_features(self, navigation_data):
        """
        Extract features from navigation data
        """
        features = {}
        
        if 'page_visits' in navigation_data:
            visits = navigation_data['page_visits']
            features['total_pages'] = len(visits)
            features['unique_pages'] = len(set(visit['page'] for visit in visits))
            features['avg_time_per_page'] = np.mean([visit['duration'] for visit in visits])
        
        if 'scroll_patterns' in navigation_data:
            scrolls = navigation_data['scroll_patterns']
            features['scroll_depth'] = np.mean([s['depth'] for s in scrolls])
            features['scroll_speed'] = np.mean([s['speed'] for s in scrolls])
        
        if 'click_patterns' in navigation_data:
            clicks = navigation_data['click_patterns']
            features['click_density'] = len(clicks)
            features['click_accuracy'] = sum(1 for c in clicks if c['successful']) / len(clicks)
        
        return features
    
    def _calculate_navigation_score(self, features):
        """
        Calculate behavioral score from navigation features
        """
        score = 0.0
        
        # Check for natural page exploration
        if 'unique_pages' in features and 'total_pages' in features:
            if features['total_pages'] > 0:
                exploration_ratio = features['unique_pages'] / features['total_pages']
                score += exploration_ratio * 0.3
        
        # Check for reasonable time spent per page
        if 'avg_time_per_page' in features:
            if 5 < features['avg_time_per_page'] < 300:  # 5 seconds to 5 minutes
                score += 0.3
        
        # Check for good click accuracy
        if 'click_accuracy' in features:
            score += features['click_accuracy'] * 0.4
        
        return min(score, 1.0)
    
    def _detect_navigation_anomalies(self, features):
        """
        Detect anomalies in navigation patterns
        """
        anomalies = []
        
        # Check for bot-like behavior
        if 'avg_time_per_page' in features:
            if features['avg_time_per_page'] < 1:  # Less than 1 second per page
                anomalies.append({
                    'type': 'Bot-like Navigation',
                    'severity': 'High',
                    'value': features['avg_time_per_page'],
                    'description': "Page visit duration too short for human behavior"
                })
        
        # Check for excessive page visits
        if 'total_pages' in features:
            if features['total_pages'] > 100:  # More than 100 pages in session
                anomalies.append({
                    'type': 'Excessive Page Visits',
                    'severity': 'Medium',
                    'value': features['total_pages'],
                    'description': "Unusually high number of page visits"
                })
        
        return anomalies
    
    def create_behavioral_profile(self, user_id, behavioral_data):
        """
        Create comprehensive behavioral profile for user
        """
        profile = {
            'user_id': user_id,
            'created_at': datetime.now().isoformat(),
            'keystroke_profile': self.analyze_keystroke_dynamics(behavioral_data.get('keystroke', {})),
            'mouse_profile': self.analyze_mouse_patterns(behavioral_data.get('mouse', {})),
            'navigation_profile': self.analyze_navigation_behavior(behavioral_data.get('navigation', {}))
        }
        
        # Calculate overall behavioral score
        scores = [
            profile['keystroke_profile']['score'],
            profile['mouse_profile']['score'],
            profile['navigation_profile']['score']
        ]
        
        profile['overall_score'] = np.mean(scores)
        profile['confidence'] = np.mean([
            profile['keystroke_profile']['confidence'],
            profile['mouse_profile']['confidence'],
            profile['navigation_profile']['confidence']
        ])
        
        # Collect all anomalies
        all_anomalies = []
        all_anomalies.extend(profile['keystroke_profile']['anomalies'])
        all_anomalies.extend(profile['mouse_profile']['anomalies'])
        all_anomalies.extend(profile['navigation_profile']['anomalies'])
        
        profile['anomalies'] = all_anomalies
        profile['risk_level'] = self._calculate_risk_level(profile['overall_score'], all_anomalies)
        
        self.user_profiles[user_id] = profile
        return profile
    
    def _calculate_risk_level(self, score, anomalies):
        """
        Calculate risk level based on score and anomalies
        """
        if score < 0.3 or len(anomalies) > 5:
            return 'High'
        elif score < 0.6 or len(anomalies) > 2:
            return 'Medium'
        else:
            return 'Low'
    
    def detect_behavioral_anomalies(self, user_id, current_behavior):
        """
        Detect anomalies in current behavior compared to profile
        """
        if user_id not in self.user_profiles:
            return {'anomalies': [], 'risk_level': 'Unknown'}
        
        profile = self.user_profiles[user_id]
        current_profile = self.create_behavioral_profile(f"temp_{user_id}", current_behavior)
        
        anomalies = []
        
        # Compare keystroke patterns
        keystroke_diff = abs(
            profile['keystroke_profile']['score'] - 
            current_profile['keystroke_profile']['score']
        )
        if keystroke_diff > self.anomaly_thresholds['keystroke_dynamics']:
            anomalies.append({
                'type': 'Keystroke Pattern Mismatch',
                'severity': 'High',
                'difference': keystroke_diff,
                'description': "Current keystroke pattern differs significantly from profile"
            })
        
        # Compare mouse patterns
        mouse_diff = abs(
            profile['mouse_profile']['score'] - 
            current_profile['mouse_profile']['score']
        )
        if mouse_diff > self.anomaly_thresholds['mouse_patterns']:
            anomalies.append({
                'type': 'Mouse Pattern Mismatch',
                'severity': 'Medium',
                'difference': mouse_diff,
                'description': "Current mouse pattern differs from profile"
            })
        
        # Compare navigation behavior
        nav_diff = abs(
            profile['navigation_profile']['score'] - 
            current_profile['navigation_profile']['score']
        )
        if nav_diff > self.anomaly_thresholds['navigation_behavior']:
            anomalies.append({
                'type': 'Navigation Behavior Mismatch',
                'severity': 'Medium',
                'difference': nav_diff,
                'description': "Current navigation behavior differs from profile"
            })
        
        # Calculate risk level
        if len(anomalies) > 2:
            risk_level = 'High'
        elif len(anomalies) > 0:
            risk_level = 'Medium'
        else:
            risk_level = 'Low'
        
        return {
            'anomalies': anomalies,
            'risk_level': risk_level,
            'confidence': current_profile['confidence']
        }
    
    def get_behavioral_insights(self, user_id):
        """
        Get behavioral insights for user
        """
        if user_id not in self.user_profiles:
            return None
        
        profile = self.user_profiles[user_id]
        
        insights = {
            'user_id': user_id,
            'overall_score': profile['overall_score'],
            'confidence': profile['confidence'],
            'risk_level': profile['risk_level'],
            'anomaly_count': len(profile['anomalies']),
            'behavioral_signature': self._generate_behavioral_signature(profile),
            'recommendations': self._generate_recommendations(profile)
        }
        
        return insights
    
    def _generate_behavioral_signature(self, profile):
        """
        Generate unique behavioral signature for user
        """
        signature_data = {
            'keystroke_score': profile['keystroke_profile']['score'],
            'mouse_score': profile['mouse_profile']['score'],
            'navigation_score': profile['navigation_profile']['score'],
            'overall_score': profile['overall_score']
        }
        
        signature_str = json.dumps(signature_data, sort_keys=True)
        return hashlib.sha256(signature_str.encode()).hexdigest()[:16]
    
    def _generate_recommendations(self, profile):
        """
        Generate recommendations based on behavioral profile
        """
        recommendations = []
        
        if profile['keystroke_profile']['score'] < 0.5:
            recommendations.append("Consider improving typing consistency")
        
        if profile['mouse_profile']['score'] < 0.5:
            recommendations.append("Mouse movement patterns need attention")
        
        if profile['navigation_profile']['score'] < 0.5:
            recommendations.append("Navigation behavior appears unusual")
        
        if len(profile['anomalies']) > 3:
            recommendations.append("Multiple behavioral anomalies detected - consider additional verification")
        
        if not recommendations:
            recommendations.append("Behavioral profile appears normal")
        
        return recommendations
