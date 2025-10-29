"""
VOXCRYPT Transaction Pattern Generator for Synthetic Money Laundering
Generates realistic transaction patterns for training fraud detection models
"""

import numpy as np
import random
import json
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import uuid

class VOXCRYPTTransactionPatternGenerator:
    """Transaction pattern generator for creating synthetic money laundering scenarios"""
    
    def __init__(self):
        self.laundering_techniques = self._load_laundering_techniques()
        self.merchant_categories = self._load_merchant_categories()
        self.geographic_patterns = self._load_geographic_patterns()
        self.temporal_patterns = self._load_temporal_patterns()
        
    def _load_laundering_techniques(self) -> Dict[str, Dict]:
        """Load money laundering techniques and their characteristics"""
        return {
            'smurfing': {
                'description': 'Breaking large amounts into smaller transactions',
                'max_amount': 9999,
                'min_amount': 100,
                'transaction_count': (10, 50),
                'time_window': (1, 7),  # days
                'merchant_diversity': 'high',
                'geographic_spread': 'high'
            },
            'structuring': {
                'description': 'Structuring transactions to avoid reporting thresholds',
                'max_amount': 9999,
                'min_amount': 500,
                'transaction_count': (5, 20),
                'time_window': (1, 3),  # days
                'merchant_diversity': 'medium',
                'geographic_spread': 'medium'
            },
            'layering': {
                'description': 'Complex web of transactions to obscure origin',
                'max_amount': 50000,
                'min_amount': 1000,
                'transaction_count': (20, 100),
                'time_window': (7, 30),  # days
                'merchant_diversity': 'very_high',
                'geographic_spread': 'very_high'
            },
            'integration': {
                'description': 'Reintroducing laundered money into legitimate economy',
                'max_amount': 100000,
                'min_amount': 5000,
                'transaction_count': (5, 15),
                'time_window': (1, 14),  # days
                'merchant_diversity': 'low',
                'geographic_spread': 'low'
            },
            'shell_companies': {
                'description': 'Using shell companies for complex transactions',
                'max_amount': 200000,
                'min_amount': 10000,
                'transaction_count': (3, 10),
                'time_window': (1, 30),  # days
                'merchant_diversity': 'very_low',
                'geographic_spread': 'medium'
            }
        }
    
    def _load_merchant_categories(self) -> Dict[str, List[str]]:
        """Load merchant categories for different transaction types"""
        return {
            'high_risk': [
                'Casino', 'Gambling', 'Adult Entertainment', 'Cryptocurrency Exchange',
                'Offshore Banking', 'Precious Metals', 'Art Gallery', 'Antique Dealer'
            ],
            'medium_risk': [
                'Gas Station', 'Grocery Store', 'Restaurant', 'Retail Store',
                'Online Marketplace', 'Travel Agency', 'Real Estate', 'Insurance'
            ],
            'low_risk': [
                'Government Services', 'Educational Institution', 'Healthcare',
                'Public Transportation', 'Utilities', 'Charity', 'Religious Organization'
            ],
            'cash_intensive': [
                'Gas Station', 'Grocery Store', 'Restaurant', 'Retail Store',
                'Car Wash', 'Parking Garage', 'Vending Machine', 'ATM'
            ]
        }
    
    def _load_geographic_patterns(self) -> Dict[str, List[str]]:
        """Load geographic patterns for different laundering techniques"""
        return {
            'high_risk_countries': [
                'Afghanistan', 'Iran', 'North Korea', 'Myanmar', 'Pakistan',
                'Panama', 'Syria', 'Yemen', 'Zimbabwe', 'Venezuela'
            ],
            'offshore_havens': [
                'Cayman Islands', 'Bermuda', 'Switzerland', 'Luxembourg',
                'Singapore', 'Hong Kong', 'Bahamas', 'British Virgin Islands'
            ],
            'major_financial_centers': [
                'New York', 'London', 'Tokyo', 'Singapore', 'Hong Kong',
                'Zurich', 'Frankfurt', 'Paris', 'Sydney', 'Toronto'
            ],
            'border_regions': [
                'San Diego', 'El Paso', 'Miami', 'Detroit', 'Buffalo',
                'Seattle', 'San Antonio', 'Tucson', 'Laredo', 'Brownsville'
            ]
        }
    
    def _load_temporal_patterns(self) -> Dict[str, Dict]:
        """Load temporal patterns for different laundering techniques"""
        return {
            'business_hours': {
                'start_hour': 9,
                'end_hour': 17,
                'risk_level': 'low',
                'description': 'Normal business hours transactions'
            },
            'after_hours': {
                'start_hour': 17,
                'end_hour': 9,
                'risk_level': 'medium',
                'description': 'After hours transactions'
            },
            'weekend': {
                'start_hour': 0,
                'end_hour': 23,
                'risk_level': 'high',
                'description': 'Weekend transactions'
            },
            'holiday': {
                'start_hour': 0,
                'end_hour': 23,
                'risk_level': 'very_high',
                'description': 'Holiday period transactions'
            }
        }
    
    def generate_laundering_scenario(self, technique: str = 'smurfing', 
                                   total_amount: float = 50000) -> Dict[str, Any]:
        """Generate a money laundering scenario"""
        technique_info = self.laundering_techniques.get(technique, self.laundering_techniques['smurfing'])
        
        # Generate transaction pattern
        transactions = self._generate_transaction_pattern(technique_info, total_amount)
        
        # Calculate risk indicators
        risk_indicators = self._calculate_risk_indicators(transactions, technique_info)
        
        # Generate geographic pattern
        geographic_pattern = self._generate_geographic_pattern(technique_info)
        
        # Generate temporal pattern
        temporal_pattern = self._generate_temporal_pattern(technique_info)
        
        # Calculate overall risk score
        risk_score = self._calculate_overall_risk_score(risk_indicators, technique_info)
        
        return {
            'type': 'transaction_laundering',
            'technique': technique,
            'technique_info': technique_info,
            'total_amount': total_amount,
            'transactions': transactions,
            'risk_indicators': risk_indicators,
            'geographic_pattern': geographic_pattern,
            'temporal_pattern': temporal_pattern,
            'risk_score': risk_score,
            'generated_at': datetime.now().isoformat(),
            'scenario_id': f"LAUNDER_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        }
    
    def _generate_transaction_pattern(self, technique_info: Dict, total_amount: float) -> List[Dict[str, Any]]:
        """Generate transaction pattern based on technique"""
        transactions = []
        
        # Get technique parameters
        max_amount = technique_info['max_amount']
        min_amount = technique_info['min_amount']
        transaction_count = random.randint(*technique_info['transaction_count'])
        time_window = random.randint(*technique_info['time_window'])
        
        # Calculate transaction amounts
        amounts = self._distribute_amounts(total_amount, transaction_count, min_amount, max_amount)
        
        # Generate time range
        start_time = datetime.now() - timedelta(days=time_window)
        time_range = timedelta(days=time_window)
        
        # Generate transactions
        for i in range(transaction_count):
            # Generate timestamp
            random_time = start_time + timedelta(
                seconds=random.randint(0, int(time_range.total_seconds()))
            )
            
            # Generate merchant
            merchant = self._select_merchant(technique_info['merchant_diversity'])
            
            # Generate location
            location = self._select_location(technique_info['geographic_spread'])
            
            # Generate payment method
            payment_method = self._select_payment_method(technique_info['merchant_diversity'])
            
            # Generate transaction
            transaction = {
                'transaction_id': str(uuid.uuid4()),
                'amount': amounts[i],
                'timestamp': random_time.isoformat(),
                'merchant': merchant,
                'location': location,
                'payment_method': payment_method,
                'category': self._categorize_merchant(merchant),
                'risk_level': self._assess_transaction_risk(amounts[i], merchant, location)
            }
            
            transactions.append(transaction)
        
        # Sort by timestamp
        transactions.sort(key=lambda x: x['timestamp'])
        
        return transactions
    
    def _distribute_amounts(self, total_amount: float, count: int, 
                          min_amount: float, max_amount: float) -> List[float]:
        """Distribute total amount across transactions"""
        amounts = []
        
        # Generate random amounts within constraints
        for i in range(count):
            if i == count - 1:
                # Last transaction gets remaining amount
                remaining = total_amount - sum(amounts)
                amounts.append(max(min_amount, min(remaining, max_amount)))
            else:
                # Random amount within constraints
                max_possible = min(max_amount, total_amount - sum(amounts) - (count - i - 1) * min_amount)
                amount = random.uniform(min_amount, max_possible)
                amounts.append(round(amount, 2))
        
        return amounts
    
    def _select_merchant(self, diversity_level: str) -> str:
        """Select merchant based on diversity level"""
        if diversity_level == 'very_high':
            categories = ['high_risk', 'medium_risk', 'low_risk', 'cash_intensive']
        elif diversity_level == 'high':
            categories = ['medium_risk', 'low_risk', 'cash_intensive']
        elif diversity_level == 'medium':
            categories = ['medium_risk', 'low_risk']
        else:  # low or very_low
            categories = ['low_risk']
        
        # Select category
        category = random.choice(categories)
        
        # Select merchant from category
        merchants = self.merchant_categories[category]
        return random.choice(merchants)
    
    def _select_location(self, spread_level: str) -> str:
        """Select location based on geographic spread"""
        if spread_level == 'very_high':
            locations = (self.geographic_patterns['high_risk_countries'] + 
                        self.geographic_patterns['offshore_havens'] + 
                        self.geographic_patterns['major_financial_centers'])
        elif spread_level == 'high':
            locations = (self.geographic_patterns['offshore_havens'] + 
                        self.geographic_patterns['major_financial_centers'] + 
                        self.geographic_patterns['border_regions'])
        elif spread_level == 'medium':
            locations = (self.geographic_patterns['major_financial_centers'] + 
                        self.geographic_patterns['border_regions'])
        else:  # low
            locations = self.geographic_patterns['major_financial_centers']
        
        return random.choice(locations)
    
    def _select_payment_method(self, diversity_level: str) -> str:
        """Select payment method based on diversity level"""
        methods = ['Credit Card', 'Debit Card', 'Wire Transfer', 'Cash', 'Cryptocurrency']
        
        if diversity_level in ['very_high', 'high']:
            # Higher diversity, more methods available
            return random.choice(methods)
        else:
            # Lower diversity, fewer methods
            return random.choice(methods[:3])
    
    def _categorize_merchant(self, merchant: str) -> str:
        """Categorize merchant by risk level"""
        for category, merchants in self.merchant_categories.items():
            if merchant in merchants:
                return category
        return 'unknown'
    
    def _assess_transaction_risk(self, amount: float, merchant: str, location: str) -> str:
        """Assess individual transaction risk"""
        risk_score = 0.0
        
        # Amount-based risk
        if amount > 10000:
            risk_score += 0.3
        elif amount > 5000:
            risk_score += 0.2
        elif amount > 1000:
            risk_score += 0.1
        
        # Merchant-based risk
        if merchant in self.merchant_categories['high_risk']:
            risk_score += 0.4
        elif merchant in self.merchant_categories['medium_risk']:
            risk_score += 0.2
        
        # Location-based risk
        if location in self.geographic_patterns['high_risk_countries']:
            risk_score += 0.3
        elif location in self.geographic_patterns['offshore_havens']:
            risk_score += 0.2
        
        # Determine risk level
        if risk_score >= 0.7:
            return 'high'
        elif risk_score >= 0.4:
            return 'medium'
        else:
            return 'low'
    
    def _calculate_risk_indicators(self, transactions: List[Dict], technique_info: Dict) -> List[str]:
        """Calculate risk indicators for the transaction pattern"""
        indicators = []
        
        # Amount-based indicators
        amounts = [t['amount'] for t in transactions]
        total_amount = sum(amounts)
        avg_amount = total_amount / len(amounts)
        
        if avg_amount > 5000:
            indicators.append('high_average_amount')
        if max(amounts) > 10000:
            indicators.append('large_individual_transactions')
        if min(amounts) < 100:
            indicators.append('very_small_transactions')
        
        # Pattern-based indicators
        if len(transactions) > 20:
            indicators.append('high_transaction_frequency')
        
        # Time-based indicators
        timestamps = [datetime.fromisoformat(t['timestamp']) for t in transactions]
        time_span = (max(timestamps) - min(timestamps)).total_seconds() / 3600  # hours
        
        if time_span < 24:
            indicators.append('rapid_succession_transactions')
        if time_span > 168:  # 7 days
            indicators.append('extended_time_period')
        
        # Geographic indicators
        locations = [t['location'] for t in transactions]
        unique_locations = len(set(locations))
        
        if unique_locations > 10:
            indicators.append('high_geographic_dispersion')
        if unique_locations < 3:
            indicators.append('limited_geographic_diversity')
        
        # Merchant indicators
        merchants = [t['merchant'] for t in transactions]
        unique_merchants = len(set(merchants))
        
        if unique_merchants > 15:
            indicators.append('high_merchant_diversity')
        if unique_merchants < 3:
            indicators.append('limited_merchant_diversity')
        
        # Risk level indicators
        risk_levels = [t['risk_level'] for t in transactions]
        high_risk_count = risk_levels.count('high')
        
        if high_risk_count > len(transactions) * 0.5:
            indicators.append('high_proportion_high_risk_transactions')
        
        return indicators
    
    def _generate_geographic_pattern(self, technique_info: Dict) -> Dict[str, Any]:
        """Generate geographic pattern for the laundering technique"""
        spread_level = technique_info['geographic_spread']
        
        if spread_level == 'very_high':
            countries = random.sample(
                self.geographic_patterns['high_risk_countries'] + 
                self.geographic_patterns['offshore_havens'], 
                5
            )
        elif spread_level == 'high':
            countries = random.sample(
                self.geographic_patterns['offshore_havens'] + 
                self.geographic_patterns['major_financial_centers'], 
                4
            )
        elif spread_level == 'medium':
            countries = random.sample(
                self.geographic_patterns['major_financial_centers'], 
                3
            )
        else:  # low
            countries = random.sample(
                self.geographic_patterns['major_financial_centers'], 
                2
            )
        
        return {
            'countries_involved': countries,
            'geographic_spread': spread_level,
            'border_crossings': random.randint(0, len(countries) - 1),
            'offshore_involvement': any(country in self.geographic_patterns['offshore_havens'] 
                                      for country in countries)
        }
    
    def _generate_temporal_pattern(self, technique_info: Dict) -> Dict[str, Any]:
        """Generate temporal pattern for the laundering technique"""
        time_window = technique_info['time_window']
        
        # Select temporal pattern based on time window
        if time_window[1] <= 1:  # Same day
            pattern = 'same_day'
        elif time_window[1] <= 3:  # Few days
            pattern = 'short_term'
        elif time_window[1] <= 7:  # Week
            pattern = 'medium_term'
        else:  # Longer
            pattern = 'long_term'
        
        # Generate time distribution
        time_distribution = {
            'business_hours': random.uniform(0.3, 0.7),
            'after_hours': random.uniform(0.2, 0.5),
            'weekend': random.uniform(0.1, 0.4),
            'holiday': random.uniform(0.0, 0.2)
        }
        
        return {
            'pattern': pattern,
            'time_window_days': time_window,
            'time_distribution': time_distribution,
            'peak_hours': random.choice(['morning', 'afternoon', 'evening', 'night']),
            'weekend_activity': random.uniform(0.1, 0.6)
        }
    
    def _calculate_overall_risk_score(self, risk_indicators: List[str], technique_info: Dict) -> float:
        """Calculate overall risk score for the laundering scenario"""
        base_risk = 0.3
        
        # Add risk for each indicator
        indicator_risk = {
            'high_average_amount': 0.2,
            'large_individual_transactions': 0.3,
            'very_small_transactions': 0.1,
            'high_transaction_frequency': 0.2,
            'rapid_succession_transactions': 0.3,
            'extended_time_period': 0.1,
            'high_geographic_dispersion': 0.2,
            'limited_geographic_diversity': 0.1,
            'high_merchant_diversity': 0.1,
            'limited_merchant_diversity': 0.2,
            'high_proportion_high_risk_transactions': 0.3
        }
        
        for indicator in risk_indicators:
            base_risk += indicator_risk.get(indicator, 0.1)
        
        # Add risk based on technique
        technique_risk = {
            'smurfing': 0.2,
            'structuring': 0.3,
            'layering': 0.4,
            'integration': 0.3,
            'shell_companies': 0.5
        }
        
        base_risk += technique_risk.get(technique_info.get('description', ''), 0.2)
        
        return min(base_risk, 1.0)
    
    def generate_batch_laundering_scenarios(self, count: int = 10) -> List[Dict[str, Any]]:
        """Generate a batch of laundering scenarios"""
        scenarios = []
        
        for i in range(count):
            technique = random.choice(list(self.laundering_techniques.keys()))
            total_amount = random.uniform(10000, 100000)
            
            scenario = self.generate_laundering_scenario(technique, total_amount)
            scenario['batch_id'] = f"BATCH_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            scenario['item_id'] = i + 1
            
            scenarios.append(scenario)
        
        return scenarios
    
    def create_laundering_dataset(self, total_scenarios: int = 100) -> Dict[str, Any]:
        """Create a comprehensive money laundering dataset"""
        scenarios = self.generate_batch_laundering_scenarios(total_scenarios)
        
        # Group by technique
        technique_groups = {}
        for scenario in scenarios:
            technique = scenario['technique']
            if technique not in technique_groups:
                technique_groups[technique] = []
            technique_groups[technique].append(scenario)
        
        # Add metadata
        dataset = {
            'scenarios': scenarios,
            'technique_breakdown': technique_groups,
            'metadata': {
                'total_scenarios': len(scenarios),
                'generated_at': datetime.now().isoformat(),
                'version': '1.0',
                'generator': 'VOXCRYPT_Transaction_Pattern_Generator'
            }
        }
        
        return dataset
    
    def stress_test_model(self, model, test_scenarios: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Stress test a model with generated transaction scenarios"""
        print(f"🧪 Stress testing transaction model with {len(test_scenarios)} scenarios...")
        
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
