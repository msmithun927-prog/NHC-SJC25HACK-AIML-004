"""
Advanced Fraud Detection Model Trainer
Implements both supervised learning and anomaly detection techniques
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.svm import SVC, OneClassSVM
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from sklearn.cluster import DBSCAN
from sklearn.decomposition import PCA
import joblib
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class FraudModelTrainer:
    """
    Advanced fraud detection model trainer supporting multiple algorithms
    """
    
    def __init__(self, models_dir="models"):
        self.models_dir = models_dir
        self.scalers = {}
        self.encoders = {}
        self.trained_models = {}
        self.feature_importance = {}
        
        # Create models directory if it doesn't exist
        os.makedirs(models_dir, exist_ok=True)
        
        # Initialize model configurations
        self.supervised_models = {
            'random_forest': RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                random_state=42,
                class_weight='balanced'
            ),
            'logistic_regression': LogisticRegression(
                random_state=42,
                class_weight='balanced',
                max_iter=1000
            ),
            'svm': SVC(
                kernel='rbf',
                probability=True,
                random_state=42,
                class_weight='balanced'
            ),
            'neural_network': MLPClassifier(
                hidden_layer_sizes=(100, 50),
                max_iter=500,
                random_state=42
            )
        }
        
        self.anomaly_models = {
            'isolation_forest': IsolationForest(
                contamination=0.1,
                random_state=42
            ),
            'one_class_svm': OneClassSVM(
                nu=0.1,
                kernel='rbf'
            ),
            'dbscan': DBSCAN(
                eps=0.5,
                min_samples=5
            )
        }
    
    def prepare_features(self, data, feature_columns=None):
        """
        Prepare features for training
        """
        if feature_columns is None:
            feature_columns = data.select_dtypes(include=[np.number]).columns.tolist()
        
        # Remove target column if present
        if 'fraud_label' in feature_columns:
            feature_columns.remove('fraud_label')
        if 'is_fraud' in feature_columns:
            feature_columns.remove('is_fraud')
        
        X = data[feature_columns].copy()
        
        # Handle missing values
        X = X.fillna(X.median())
        
        # Scale features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        self.scalers['main'] = scaler
        
        return X_scaled, feature_columns
    
    def create_synthetic_features(self, data):
        """
        Create synthetic features for better fraud detection
        """
        features = data.copy()
        
        # Text-based features
        if 'text' in features.columns:
            features['text_length'] = features['text'].str.len()
            features['text_word_count'] = features['text'].str.split().str.len()
            features['text_uppercase_ratio'] = features['text'].str.count(r'[A-Z]') / features['text_length']
            features['text_digit_ratio'] = features['text'].str.count(r'[0-9]') / features['text_length']
            features['text_special_char_ratio'] = features['text'].str.count(r'[^a-zA-Z0-9\s]') / features['text_length']
        
        # Risk score features
        if 'risk_score' in features.columns:
            features['risk_score_squared'] = features['risk_score'] ** 2
            features['risk_score_log'] = np.log1p(features['risk_score'])
        
        # Time-based features
        if 'timestamp' in features.columns:
            features['timestamp'] = pd.to_datetime(features['timestamp'])
            features['hour'] = features['timestamp'].dt.hour
            features['day_of_week'] = features['timestamp'].dt.dayofweek
            features['is_weekend'] = features['day_of_week'].isin([5, 6]).astype(int)
        
        # Interaction features
        if 'risk_score' in features.columns and 'text_length' in features.columns:
            features['risk_text_interaction'] = features['risk_score'] * features['text_length']
        
        return features
    
    def train_supervised_models(self, X, y, test_size=0.2):
        """
        Train supervised learning models
        """
        print("🔄 Training Supervised Learning Models...")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42, stratify=y
        )
        
        results = {}
        
        for name, model in self.supervised_models.items():
            print(f"  Training {name}...")
            
            try:
                # Train model
                model.fit(X_train, y_train)
                
                # Make predictions
                y_pred = model.predict(X_test)
                y_pred_proba = model.predict_proba(X_test)[:, 1] if hasattr(model, 'predict_proba') else None
                
                # Calculate metrics
                accuracy = model.score(X_test, y_test)
                auc_score = roc_auc_score(y_test, y_pred_proba) if y_pred_proba is not None else None
                
                # Cross-validation score
                cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='roc_auc')
                
                results[name] = {
                    'model': model,
                    'accuracy': accuracy,
                    'auc_score': auc_score,
                    'cv_mean': cv_scores.mean(),
                    'cv_std': cv_scores.std(),
                    'y_test': y_test,
                    'y_pred': y_pred,
                    'y_pred_proba': y_pred_proba
                }
                
                # Feature importance (if available)
                if hasattr(model, 'feature_importances_'):
                    self.feature_importance[name] = model.feature_importances_
                
                print(f"    ✅ {name}: Accuracy={accuracy:.3f}, AUC={auc_score:.3f}")
                
            except Exception as e:
                print(f"    ❌ {name}: Error - {str(e)}")
                results[name] = {'error': str(e)}
        
        # Save best model
        best_model_name = max(
            [name for name, result in results.items() if 'error' not in result],
            key=lambda x: results[x]['auc_score'] if results[x]['auc_score'] else 0
        )
        
        if best_model_name in results:
            self.trained_models['supervised'] = results[best_model_name]['model']
            self.save_model('supervised', results[best_model_name]['model'])
            print(f"  🏆 Best supervised model: {best_model_name}")
        
        return results
    
    def train_anomaly_models(self, X, contamination=0.1):
        """
        Train anomaly detection models
        """
        print("🔄 Training Anomaly Detection Models...")
        
        results = {}
        
        for name, model in self.anomaly_models.items():
            print(f"  Training {name}...")
            
            try:
                if name == 'dbscan':
                    # DBSCAN doesn't have fit/predict, use fit_predict
                    y_pred = model.fit_predict(X)
                    y_pred = (y_pred == -1).astype(int)  # Convert to binary (anomaly=1, normal=0)
                    
                    results[name] = {
                        'model': model,
                        'y_pred': y_pred,
                        'n_anomalies': np.sum(y_pred),
                        'anomaly_ratio': np.mean(y_pred)
                    }
                else:
                    # Train model
                    model.fit(X)
                    
                    # Make predictions
                    y_pred = model.predict(X)
                    y_pred = (y_pred == -1).astype(int)  # Convert to binary (anomaly=1, normal=0)
                    
                    # Get anomaly scores
                    if hasattr(model, 'decision_function'):
                        anomaly_scores = model.decision_function(X)
                    elif hasattr(model, 'score_samples'):
                        anomaly_scores = model.score_samples(X)
                    else:
                        anomaly_scores = None
                    
                    results[name] = {
                        'model': model,
                        'y_pred': y_pred,
                        'anomaly_scores': anomaly_scores,
                        'n_anomalies': np.sum(y_pred),
                        'anomaly_ratio': np.mean(y_pred)
                    }
                
                print(f"    ✅ {name}: {np.sum(y_pred)} anomalies detected ({np.mean(y_pred):.1%})")
                
            except Exception as e:
                print(f"    ❌ {name}: Error - {str(e)}")
                results[name] = {'error': str(e)}
        
        # Save best model (Isolation Forest is usually most reliable)
        if 'isolation_forest' in results and 'error' not in results['isolation_forest']:
            self.trained_models['anomaly'] = results['isolation_forest']['model']
            self.save_model('anomaly', results['isolation_forest']['model'])
            print(f"  🏆 Best anomaly model: isolation_forest")
        
        return results
    
    def train_ensemble_model(self, X, y, supervised_results, anomaly_results):
        """
        Train ensemble model combining supervised and anomaly detection
        """
        print("🔄 Training Ensemble Model...")
        
        # Split data for ensemble training
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Create ensemble features for training data
        ensemble_features_train = []
        
        # Add supervised predictions on training data
        for name, result in supervised_results.items():
            if 'error' not in result and 'model' in result:
                model = result['model']
                if hasattr(model, 'predict_proba'):
                    train_pred_proba = model.predict_proba(X_train)[:, 1]
                    ensemble_features_train.append(train_pred_proba)
        
        # Add anomaly scores on training data
        for name, result in anomaly_results.items():
            if 'error' not in result and 'model' in result:
                model = result['model']
                if hasattr(model, 'decision_function'):
                    train_scores = model.decision_function(X_train)
                elif hasattr(model, 'score_samples'):
                    train_scores = model.score_samples(X_train)
                else:
                    continue
                
                # Normalize scores to 0-1 range
                train_scores = (train_scores - train_scores.min()) / (train_scores.max() - train_scores.min())
                ensemble_features_train.append(train_scores)
        
        if not ensemble_features_train:
            print("  ❌ No valid models for ensemble")
            return None
        
        # Combine training features
        X_ensemble_train = np.column_stack(ensemble_features_train)
        
        # Train ensemble model
        ensemble_model = RandomForestClassifier(
            n_estimators=50,
            max_depth=5,
            random_state=42,
            class_weight='balanced'
        )
        
        ensemble_model.fit(X_ensemble_train, y_train)
        
        # Create ensemble features for test data
        ensemble_features_test = []
        
        # Add supervised predictions on test data
        for name, result in supervised_results.items():
            if 'error' not in result and 'model' in result:
                model = result['model']
                if hasattr(model, 'predict_proba'):
                    test_pred_proba = model.predict_proba(X_test)[:, 1]
                    ensemble_features_test.append(test_pred_proba)
        
        # Add anomaly scores on test data
        for name, result in anomaly_results.items():
            if 'error' not in result and 'model' in result:
                model = result['model']
                if hasattr(model, 'decision_function'):
                    test_scores = model.decision_function(X_test)
                elif hasattr(model, 'score_samples'):
                    test_scores = model.score_samples(X_test)
                else:
                    continue
                
                # Normalize scores to 0-1 range
                test_scores = (test_scores - test_scores.min()) / (test_scores.max() - test_scores.min())
                ensemble_features_test.append(test_scores)
        
        # Combine test features
        X_ensemble_test = np.column_stack(ensemble_features_test)
        
        # Evaluate ensemble
        y_pred = ensemble_model.predict(X_ensemble_test)
        y_pred_proba = ensemble_model.predict_proba(X_ensemble_test)[:, 1]
        
        accuracy = ensemble_model.score(X_ensemble_test, y_test)
        auc_score = roc_auc_score(y_test, y_pred_proba)
        
        print(f"  ✅ Ensemble: Accuracy={accuracy:.3f}, AUC={auc_score:.3f}")
        
        self.trained_models['ensemble'] = ensemble_model
        self.save_model('ensemble', ensemble_model)
        
        return {
            'model': ensemble_model,
            'accuracy': accuracy,
            'auc_score': auc_score,
            'y_test': y_test,
            'y_pred': y_pred,
            'y_pred_proba': y_pred_proba
        }
    
    def save_model(self, model_type, model):
        """
        Save trained model to disk
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"fraud_{model_type}_model_{timestamp}.joblib"
        filepath = os.path.join(self.models_dir, filename)
        
        joblib.dump(model, filepath)
        print(f"  💾 Model saved: {filepath}")
        
        return filepath
    
    def load_model(self, model_path):
        """
        Load trained model from disk
        """
        return joblib.load(model_path)
    
    def predict_fraud(self, X, model_type='ensemble'):
        """
        Predict fraud using trained model
        """
        if model_type not in self.trained_models:
            raise ValueError(f"Model {model_type} not trained")
        
        model = self.trained_models[model_type]
        
        if model_type == 'anomaly':
            predictions = model.predict(X)
            predictions = (predictions == -1).astype(int)
            
            if hasattr(model, 'decision_function'):
                scores = model.decision_function(X)
            else:
                scores = None
        elif model_type == 'ensemble':
            # For ensemble model, we need to create ensemble features
            # This is a simplified version - in practice, you'd need to store
            # the individual models used in the ensemble
            predictions = model.predict(X)
            scores = model.predict_proba(X)[:, 1] if hasattr(model, 'predict_proba') else None
        else:
            predictions = model.predict(X)
            scores = model.predict_proba(X)[:, 1] if hasattr(model, 'predict_proba') else None
        
        return predictions, scores
    
    def get_feature_importance(self, model_name='random_forest', top_n=10):
        """
        Get feature importance for trained model
        """
        if model_name not in self.feature_importance:
            return None
        
        importance = self.feature_importance[model_name]
        indices = np.argsort(importance)[::-1][:top_n]
        
        return {
            'indices': indices,
            'importance': importance[indices],
            'feature_names': [f'feature_{i}' for i in indices]
        }
    
    def generate_training_report(self, supervised_results, anomaly_results, ensemble_result=None):
        """
        Generate comprehensive training report
        """
        report = {
            'timestamp': datetime.now().isoformat(),
            'supervised_models': {},
            'anomaly_models': {},
            'ensemble_model': None,
            'summary': {}
        }
        
        # Supervised models summary
        for name, result in supervised_results.items():
            if 'error' not in result:
                report['supervised_models'][name] = {
                    'accuracy': result['accuracy'],
                    'auc_score': result['auc_score'],
                    'cv_mean': result['cv_mean'],
                    'cv_std': result['cv_std']
                }
        
        # Anomaly models summary
        for name, result in anomaly_results.items():
            if 'error' not in result:
                report['anomaly_models'][name] = {
                    'n_anomalies': result['n_anomalies'],
                    'anomaly_ratio': result['anomaly_ratio']
                }
        
        # Ensemble model summary
        if ensemble_result:
            report['ensemble_model'] = {
                'accuracy': ensemble_result['accuracy'],
                'auc_score': ensemble_result['auc_score']
            }
        
        # Overall summary
        if report['supervised_models']:
            best_supervised = max(
                report['supervised_models'].items(),
                key=lambda x: x[1]['auc_score'] if x[1]['auc_score'] else 0
            )
            report['summary']['best_supervised'] = best_supervised
        
        if report['anomaly_models']:
            best_anomaly = max(
                report['anomaly_models'].items(),
                key=lambda x: x[1]['anomaly_ratio']
            )
            report['summary']['best_anomaly'] = best_anomaly
        
        return report

def create_synthetic_fraud_dataset(n_samples=1000, fraud_ratio=0.2):
    """
    Create synthetic fraud dataset for training
    """
    np.random.seed(42)
    
    # Generate features
    data = {
        'text_length': np.random.normal(100, 30, n_samples),
        'text_word_count': np.random.normal(20, 8, n_samples),
        'text_uppercase_ratio': np.random.beta(2, 8, n_samples),
        'text_digit_ratio': np.random.beta(1, 9, n_samples),
        'text_special_char_ratio': np.random.beta(1, 9, n_samples),
        'risk_score': np.random.beta(2, 5, n_samples),
        'hour': np.random.randint(0, 24, n_samples),
        'day_of_week': np.random.randint(0, 7, n_samples),
        'transaction_amount': np.random.lognormal(5, 1, n_samples),
        'user_age': np.random.normal(35, 10, n_samples),
        'account_age_days': np.random.exponential(365, n_samples)
    }
    
    df = pd.DataFrame(data)
    
    # Create fraud labels based on feature combinations
    fraud_conditions = (
        (df['text_uppercase_ratio'] > 0.3) |
        (df['text_digit_ratio'] > 0.2) |
        (df['risk_score'] > 0.7) |
        (df['transaction_amount'] > df['transaction_amount'].quantile(0.95)) |
        (df['hour'] < 6) | (df['hour'] > 22)
    )
    
    # Ensure we have the right fraud ratio
    n_fraud = int(n_samples * fraud_ratio)
    fraud_indices = np.random.choice(
        df[fraud_conditions].index, 
        size=min(n_fraud, fraud_conditions.sum()), 
        replace=False
    )
    
    df['is_fraud'] = 0
    df.loc[fraud_indices, 'is_fraud'] = 1
    
    # Add some random fraud cases to reach target ratio
    remaining_fraud = n_fraud - len(fraud_indices)
    if remaining_fraud > 0:
        additional_fraud = np.random.choice(
            df[df['is_fraud'] == 0].index,
            size=remaining_fraud,
            replace=False
        )
        df.loc[additional_fraud, 'is_fraud'] = 1
    
    return df

def main():
    """
    Main training function
    """
    print("🚀 Starting Fraud Detection Model Training...")
    
    # Create trainer
    trainer = FraudModelTrainer()
    
    # Generate synthetic dataset
    print("📊 Generating synthetic fraud dataset...")
    data = create_synthetic_fraud_dataset(n_samples=2000, fraud_ratio=0.25)
    
    # Create synthetic features
    data = trainer.create_synthetic_features(data)
    
    # Prepare features
    X, feature_columns = trainer.prepare_features(data)
    y = data['is_fraud'].values
    
    print(f"📈 Dataset: {len(data)} samples, {len(feature_columns)} features")
    print(f"🎯 Fraud ratio: {y.mean():.1%}")
    
    # Train supervised models
    supervised_results = trainer.train_supervised_models(X, y)
    
    # Train anomaly detection models
    anomaly_results = trainer.train_anomaly_models(X)
    
    # Train ensemble model
    ensemble_result = trainer.train_ensemble_model(X, y, supervised_results, anomaly_results)
    
    # Generate report
    report = trainer.generate_training_report(supervised_results, anomaly_results, ensemble_result)
    
    print("\n📋 Training Report:")
    print(f"  Supervised Models: {len([r for r in supervised_results.values() if 'error' not in r])}")
    print(f"  Anomaly Models: {len([r for r in anomaly_results.values() if 'error' not in r])}")
    print(f"  Ensemble Model: {'✅' if ensemble_result else '❌'}")
    
    if report['summary'].get('best_supervised'):
        best_name, best_metrics = report['summary']['best_supervised']
        print(f"  🏆 Best Supervised: {best_name} (AUC: {best_metrics['auc_score']:.3f})")
    
    if report['summary'].get('best_anomaly'):
        best_name, best_metrics = report['summary']['best_anomaly']
        print(f"  🏆 Best Anomaly: {best_name} (Anomaly Ratio: {best_metrics['anomaly_ratio']:.1%})")
    
    print("\n✅ Training completed successfully!")
    
    return trainer, report

if __name__ == "__main__":
    trainer, report = main()
