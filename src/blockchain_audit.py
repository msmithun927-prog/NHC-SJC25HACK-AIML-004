"""
Blockchain Immutable Audit Trail for VOXCRYPT
Implements blockchain-based audit trail with smart contracts
"""

import hashlib
import json
import time
from datetime import datetime
from typing import Dict, List, Any
import numpy as np

class BlockchainAuditTrail:
    """
    Blockchain-based immutable audit trail system
    """
    
    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        self.difficulty = 4  # Mining difficulty
        self.mining_reward = 1.0
        
        # Create genesis block
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """
        Create the first block in the chain
        """
        genesis_block = {
            'index': 0,
            'timestamp': datetime.now().isoformat(),
            'transactions': [],
            'previous_hash': '0',
            'nonce': 0,
            'hash': self.calculate_hash({
                'index': 0,
                'timestamp': datetime.now().isoformat(),
                'transactions': [],
                'previous_hash': '0',
                'nonce': 0
            })
        }
        
        self.chain.append(genesis_block)
    
    def calculate_hash(self, block):
        """
        Calculate SHA-256 hash of a block
        """
        block_string = json.dumps(block, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, miner_address):
        """
        Mine a new block with pending transactions
        """
        if not self.pending_transactions:
            return None
        
        # Add mining reward transaction
        reward_transaction = {
            'from': 'system',
            'to': miner_address,
            'amount': self.mining_reward,
            'type': 'mining_reward',
            'timestamp': datetime.now().isoformat()
        }
        self.pending_transactions.append(reward_transaction)
        
        # Create new block
        new_block = {
            'index': len(self.chain),
            'timestamp': datetime.now().isoformat(),
            'transactions': self.pending_transactions.copy(),
            'previous_hash': self.chain[-1]['hash'],
            'nonce': 0
        }
        
        # Mine the block (proof of work)
        start_time = time.time()
        while not self.is_valid_proof(new_block):
            new_block['nonce'] += 1
        
        mining_time = time.time() - start_time
        new_block['mining_time'] = mining_time
        new_block['hash'] = self.calculate_hash(new_block)
        
        # Add block to chain
        self.chain.append(new_block)
        
        # Clear pending transactions
        self.pending_transactions = []
        
        return new_block
    
    def is_valid_proof(self, block):
        """
        Check if block has valid proof of work
        """
        block_string = json.dumps(block, sort_keys=True)
        hash_value = hashlib.sha256(block_string.encode()).hexdigest()
        return hash_value.startswith('0' * self.difficulty)
    
    def add_fraud_analysis_transaction(self, analysis_data, user_id):
        """
        Add fraud analysis transaction to blockchain
        """
        transaction = {
            'from': user_id,
            'to': 'voxcrypt_system',
            'amount': 0,
            'type': 'fraud_analysis',
            'timestamp': datetime.now().isoformat(),
            'data': {
                'analysis_id': analysis_data.get('analysis_id', ''),
                'fraud_probability': analysis_data.get('fraud_probability', 0),
                'risk_level': analysis_data.get('risk_level', 'Unknown'),
                'analysis_type': analysis_data.get('analysis_type', 'multimodal'),
                'confidence': analysis_data.get('confidence', 0),
                'features_analyzed': analysis_data.get('features_analyzed', []),
                'model_used': analysis_data.get('model_used', 'ensemble'),
                'processing_time': analysis_data.get('processing_time', 0)
            },
            'hash': ''
        }
        
        # Calculate transaction hash
        transaction_string = json.dumps(transaction, sort_keys=True)
        transaction['hash'] = hashlib.sha256(transaction_string.encode()).hexdigest()
        
        self.pending_transactions.append(transaction)
        return transaction['hash']
    
    def add_model_training_transaction(self, training_data, model_id):
        """
        Add model training transaction to blockchain
        """
        transaction = {
            'from': 'voxcrypt_system',
            'to': 'model_registry',
            'amount': 0,
            'type': 'model_training',
            'timestamp': datetime.now().isoformat(),
            'data': {
                'model_id': model_id,
                'model_type': training_data.get('model_type', 'unknown'),
                'accuracy': training_data.get('accuracy', 0),
                'auc_score': training_data.get('auc_score', 0),
                'training_samples': training_data.get('training_samples', 0),
                'features_used': training_data.get('features_used', []),
                'hyperparameters': training_data.get('hyperparameters', {}),
                'training_time': training_data.get('training_time', 0),
                'model_hash': training_data.get('model_hash', '')
            },
            'hash': ''
        }
        
        # Calculate transaction hash
        transaction_string = json.dumps(transaction, sort_keys=True)
        transaction['hash'] = hashlib.sha256(transaction_string.encode()).hexdigest()
        
        self.pending_transactions.append(transaction)
        return transaction['hash']
    
    def add_threat_detection_transaction(self, threat_data, severity):
        """
        Add threat detection transaction to blockchain
        """
        transaction = {
            'from': 'threat_intelligence',
            'to': 'voxcrypt_system',
            'amount': 0,
            'type': 'threat_detection',
            'timestamp': datetime.now().isoformat(),
            'data': {
                'threat_id': threat_data.get('threat_id', ''),
                'threat_type': threat_data.get('threat_type', 'unknown'),
                'severity': severity,
                'description': threat_data.get('description', ''),
                'source_ip': threat_data.get('source_ip', ''),
                'target_system': threat_data.get('target_system', 'voxcrypt'),
                'detection_method': threat_data.get('detection_method', 'ai_analysis'),
                'confidence': threat_data.get('confidence', 0),
                'mitigation_actions': threat_data.get('mitigation_actions', [])
            },
            'hash': ''
        }
        
        # Calculate transaction hash
        transaction_string = json.dumps(transaction, sort_keys=True)
        transaction['hash'] = hashlib.sha256(transaction_string.encode()).hexdigest()
        
        self.pending_transactions.append(transaction)
        return transaction['hash']
    
    def verify_chain_integrity(self):
        """
        Verify the integrity of the blockchain
        """
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]
            
            # Check if current block hash is valid
            if current_block['hash'] != self.calculate_hash(current_block):
                return False, f"Invalid hash at block {i}"
            
            # Check if current block points to previous block
            if current_block['previous_hash'] != previous_block['hash']:
                return False, f"Invalid previous hash at block {i}"
            
            # Check if block has valid proof of work
            if not self.is_valid_proof(current_block):
                return False, f"Invalid proof of work at block {i}"
        
        return True, "Chain integrity verified"
    
    def get_chain_statistics(self):
        """
        Get blockchain statistics
        """
        total_transactions = sum(len(block['transactions']) for block in self.chain)
        
        # Count transaction types
        transaction_types = {}
        for block in self.chain:
            for transaction in block['transactions']:
                tx_type = transaction['type']
                transaction_types[tx_type] = transaction_types.get(tx_type, 0) + 1
        
        # Calculate average mining time
        mining_times = [block.get('mining_time', 0) for block in self.chain[1:]]
        avg_mining_time = np.mean(mining_times) if mining_times else 0
        
        return {
            'total_blocks': len(self.chain),
            'total_transactions': total_transactions,
            'transaction_types': transaction_types,
            'average_mining_time': avg_mining_time,
            'chain_length': len(self.chain),
            'difficulty': self.difficulty,
            'last_block_hash': self.chain[-1]['hash'] if self.chain else None
        }
    
    def search_transactions(self, query_type=None, user_id=None, date_range=None):
        """
        Search transactions in the blockchain
        """
        results = []
        
        for block in self.chain:
            for transaction in block['transactions']:
                # Filter by type
                if query_type and transaction['type'] != query_type:
                    continue
                
                # Filter by user
                if user_id and transaction['from'] != user_id and transaction['to'] != user_id:
                    continue
                
                # Filter by date range
                if date_range:
                    tx_date = datetime.fromisoformat(transaction['timestamp'])
                    if not (date_range['start'] <= tx_date <= date_range['end']):
                        continue
                
                results.append({
                    'block_index': block['index'],
                    'transaction': transaction,
                    'block_timestamp': block['timestamp']
                })
        
        return results
    
    def get_fraud_analysis_history(self, user_id=None, limit=100):
        """
        Get fraud analysis history from blockchain
        """
        fraud_transactions = self.search_transactions(query_type='fraud_analysis', user_id=user_id)
        
        # Sort by timestamp (newest first)
        fraud_transactions.sort(key=lambda x: x['block_timestamp'], reverse=True)
        
        # Limit results
        return fraud_transactions[:limit]
    
    def get_model_training_history(self, limit=50):
        """
        Get model training history from blockchain
        """
        training_transactions = self.search_transactions(query_type='model_training')
        
        # Sort by timestamp (newest first)
        training_transactions.sort(key=lambda x: x['block_timestamp'], reverse=True)
        
        # Limit results
        return training_transactions[:limit]
    
    def get_threat_detection_history(self, severity=None, limit=100):
        """
        Get threat detection history from blockchain
        """
        threat_transactions = self.search_transactions(query_type='threat_detection')
        
        # Filter by severity if specified
        if severity:
            threat_transactions = [
                tx for tx in threat_transactions 
                if tx['transaction']['data'].get('severity') == severity
            ]
        
        # Sort by timestamp (newest first)
        threat_transactions.sort(key=lambda x: x['block_timestamp'], reverse=True)
        
        # Limit results
        return threat_transactions[:limit]
    
    def create_audit_report(self, start_date=None, end_date=None):
        """
        Create comprehensive audit report
        """
        if not start_date:
            start_date = datetime.min
        if not end_date:
            end_date = datetime.now()
        
        date_range = {'start': start_date, 'end': end_date}
        
        # Get all transactions in date range
        all_transactions = self.search_transactions(date_range=date_range)
        
        # Analyze transaction patterns
        analysis_stats = {
            'total_fraud_analyses': 0,
            'high_risk_analyses': 0,
            'model_trainings': 0,
            'threat_detections': 0,
            'critical_threats': 0
        }
        
        for tx_data in all_transactions:
            transaction = tx_data['transaction']
            
            if transaction['type'] == 'fraud_analysis':
                analysis_stats['total_fraud_analyses'] += 1
                if transaction['data'].get('risk_level') == 'HIGH':
                    analysis_stats['high_risk_analyses'] += 1
            
            elif transaction['type'] == 'model_training':
                analysis_stats['model_trainings'] += 1
            
            elif transaction['type'] == 'threat_detection':
                analysis_stats['threat_detections'] += 1
                if transaction['data'].get('severity') == 'Critical':
                    analysis_stats['critical_threats'] += 1
        
        # Calculate risk metrics
        risk_metrics = {
            'fraud_detection_rate': analysis_stats['high_risk_analyses'] / max(analysis_stats['total_fraud_analyses'], 1),
            'threat_criticality_rate': analysis_stats['critical_threats'] / max(analysis_stats['threat_detections'], 1),
            'system_activity_level': len(all_transactions)
        }
        
        # Chain integrity check
        integrity_valid, integrity_message = self.verify_chain_integrity()
        
        report = {
            'report_id': hashlib.sha256(f"{start_date}_{end_date}_{time.time()}".encode()).hexdigest()[:16],
            'generated_at': datetime.now().isoformat(),
            'date_range': {
                'start': start_date.isoformat(),
                'end': end_date.isoformat()
            },
            'chain_integrity': {
                'valid': integrity_valid,
                'message': integrity_message
            },
            'statistics': analysis_stats,
            'risk_metrics': risk_metrics,
            'total_transactions': len(all_transactions),
            'blockchain_stats': self.get_chain_statistics()
        }
        
        return report
    
    def export_chain_data(self, format='json'):
        """
        Export blockchain data in specified format
        """
        if format == 'json':
            return json.dumps(self.chain, indent=2)
        elif format == 'csv':
            # Convert to CSV format
            import pandas as pd
            
            rows = []
            for block in self.chain:
                for transaction in block['transactions']:
                    rows.append({
                        'block_index': block['index'],
                        'block_timestamp': block['timestamp'],
                        'transaction_type': transaction['type'],
                        'from': transaction['from'],
                        'to': transaction['to'],
                        'amount': transaction['amount'],
                        'transaction_hash': transaction['hash'],
                        'block_hash': block['hash']
                    })
            
            df = pd.DataFrame(rows)
            return df.to_csv(index=False)
        else:
            raise ValueError(f"Unsupported format: {format}")

class SmartContract:
    """
    Smart contract functionality for VOXCRYPT
    """
    
    def __init__(self, blockchain):
        self.blockchain = blockchain
        self.contracts = {}
    
    def deploy_fraud_detection_contract(self, contract_id, conditions):
        """
        Deploy fraud detection smart contract
        """
        contract = {
            'contract_id': contract_id,
            'type': 'fraud_detection',
            'conditions': conditions,
            'deployed_at': datetime.now().isoformat(),
            'status': 'active',
            'executions': 0,
            'successful_executions': 0
        }
        
        self.contracts[contract_id] = contract
        
        # Add deployment transaction to blockchain
        transaction = {
            'from': 'contract_deployer',
            'to': 'smart_contract_registry',
            'amount': 0,
            'type': 'contract_deployment',
            'timestamp': datetime.now().isoformat(),
            'data': contract,
            'hash': ''
        }
        
        transaction_string = json.dumps(transaction, sort_keys=True)
        transaction['hash'] = hashlib.sha256(transaction_string.encode()).hexdigest()
        
        self.blockchain.pending_transactions.append(transaction)
        return contract_id
    
    def execute_fraud_contract(self, contract_id, analysis_data):
        """
        Execute fraud detection smart contract
        """
        if contract_id not in self.contracts:
            return {'success': False, 'error': 'Contract not found'}
        
        contract = self.contracts[contract_id]
        contract['executions'] += 1
        
        # Check conditions
        conditions_met = self._check_conditions(contract['conditions'], analysis_data)
        
        if conditions_met:
            contract['successful_executions'] += 1
            
            # Execute contract actions
            actions = self._execute_contract_actions(contract, analysis_data)
            
            return {
                'success': True,
                'actions_executed': actions,
                'contract_id': contract_id
            }
        else:
            return {
                'success': False,
                'reason': 'Contract conditions not met',
                'contract_id': contract_id
            }
    
    def _check_conditions(self, conditions, analysis_data):
        """
        Check if contract conditions are met
        """
        for condition in conditions:
            if condition['type'] == 'fraud_probability_threshold':
                if analysis_data.get('fraud_probability', 0) < condition['threshold']:
                    return False
            
            elif condition['type'] == 'risk_level':
                if analysis_data.get('risk_level') not in condition['levels']:
                    return False
            
            elif condition['type'] == 'confidence_threshold':
                if analysis_data.get('confidence', 0) < condition['threshold']:
                    return False
        
        return True
    
    def _execute_contract_actions(self, contract, analysis_data):
        """
        Execute contract actions
        """
        actions = []
        
        # Example actions based on contract type
        if contract['type'] == 'fraud_detection':
            if analysis_data.get('fraud_probability', 0) > 0.8:
                actions.append({
                    'type': 'block_transaction',
                    'reason': 'High fraud probability detected',
                    'timestamp': datetime.now().isoformat()
                })
            
            if analysis_data.get('risk_level') == 'CRITICAL':
                actions.append({
                    'type': 'alert_security_team',
                    'reason': 'Critical risk level detected',
                    'timestamp': datetime.now().isoformat()
                })
        
        return actions
