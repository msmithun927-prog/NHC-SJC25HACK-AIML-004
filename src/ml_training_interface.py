"""
ML Training Interface for VOXCRYPT
Provides interactive model training capabilities
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
from datetime import datetime
from fraud_model_trainer import FraudModelTrainer, create_synthetic_fraud_dataset

class MLTrainingInterface:
    """
    Interactive ML training interface for Streamlit
    """
    
    def __init__(self):
        self.trainer = FraudModelTrainer()
        self.training_data = None
        self.training_results = None
    
    def render_training_interface(self):
        """
        Render the main training interface
        """
        st.markdown("### 🤖 Machine Learning Training Interface")
        
        # Training options
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📊 Data Configuration")
            
            # Data source selection
            data_source = st.selectbox(
                "Data Source:",
                ["Synthetic Dataset", "Upload CSV", "Use Analysis History"],
                help="Choose the data source for training"
            )
            
            # Dataset parameters
            if data_source == "Synthetic Dataset":
                n_samples = st.slider("Number of Samples:", 500, 5000, 2000)
                fraud_ratio = st.slider("Fraud Ratio:", 0.05, 0.5, 0.25, 0.05)
                
                if st.button("🔄 Generate Synthetic Dataset", type="primary"):
                    with st.spinner("Generating synthetic dataset..."):
                        self.training_data = create_synthetic_fraud_dataset(
                            n_samples=n_samples, 
                            fraud_ratio=fraud_ratio
                        )
                        st.success(f"✅ Generated {len(self.training_data)} samples")
            
            elif data_source == "Upload CSV":
                uploaded_file = st.file_uploader(
                    "Upload CSV file:",
                    type=['csv'],
                    help="Upload a CSV file with fraud detection data"
                )
                
                if uploaded_file is not None:
                    try:
                        self.training_data = pd.read_csv(uploaded_file)
                        st.success(f"✅ Loaded {len(self.training_data)} samples")
                    except Exception as e:
                        st.error(f"❌ Error loading file: {str(e)}")
            
            elif data_source == "Use Analysis History":
                if st.button("📊 Load Analysis History"):
                    with st.spinner("Loading analysis history..."):
                        try:
                            from data_manager import VOXCRYPTDataManager
                            data_manager = VOXCRYPTDataManager()
                            history = data_manager.get_all_analyses()
                            
                            if history:
                                # Convert to DataFrame
                                df_data = []
                                for analysis in history:
                                    df_data.append({
                                        'risk_score': analysis.get('risk_score', 0),
                                        'fraud_probability': analysis.get('fraud_probability', 0),
                                        'timestamp': analysis.get('timestamp', ''),
                                        'analysis_type': analysis.get('analysis_type', ''),
                                        'is_fraud': 1 if analysis.get('risk_score', 0) > 0.7 else 0
                                    })
                                
                                self.training_data = pd.DataFrame(df_data)
                                st.success(f"✅ Loaded {len(self.training_data)} historical analyses")
                            else:
                                st.warning("⚠️ No analysis history found")
                        except Exception as e:
                            st.error(f"❌ Error loading history: {str(e)}")
        
        with col2:
            st.markdown("#### ⚙️ Model Configuration")
            
            # Model selection
            st.markdown("**Supervised Learning Models:**")
            use_random_forest = st.checkbox("Random Forest", value=True)
            use_logistic_regression = st.checkbox("Logistic Regression", value=True)
            use_svm = st.checkbox("SVM", value=False)
            use_neural_network = st.checkbox("Neural Network", value=False)
            
            st.markdown("**Anomaly Detection Models:**")
            use_isolation_forest = st.checkbox("Isolation Forest", value=True)
            use_one_class_svm = st.checkbox("One-Class SVM", value=False)
            use_dbscan = st.checkbox("DBSCAN", value=False)
            
            # Training parameters
            test_size = st.slider("Test Size:", 0.1, 0.4, 0.2, 0.05)
            contamination = st.slider("Anomaly Contamination:", 0.05, 0.3, 0.1, 0.05)
        
        # Display dataset info
        if self.training_data is not None:
            self.display_dataset_info()
        
        # Training section
        if self.training_data is not None:
            st.markdown("---")
            st.markdown("#### 🚀 Model Training")
            
            col_train1, col_train2 = st.columns([2, 1])
            
            with col_train1:
                if st.button("🏋️ Start Training", type="primary", use_container_width=True):
                    self.start_training(
                        use_random_forest, use_logistic_regression, use_svm, use_neural_network,
                        use_isolation_forest, use_one_class_svm, use_dbscan,
                        test_size, contamination
                    )
            
            with col_train2:
                if st.button("💾 Save Models", use_container_width=True):
                    self.save_trained_models()
        
        # Display training results
        if self.training_results is not None:
            self.display_training_results()
    
    def display_dataset_info(self):
        """
        Display dataset information
        """
        st.markdown("#### 📈 Dataset Information")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Samples", len(self.training_data))
        
        with col2:
            fraud_count = self.training_data['is_fraud'].sum() if 'is_fraud' in self.training_data.columns else 0
            st.metric("Fraud Cases", fraud_count)
        
        with col3:
            fraud_ratio = fraud_count / len(self.training_data) if len(self.training_data) > 0 else 0
            st.metric("Fraud Ratio", f"{fraud_ratio:.1%}")
        
        with col4:
            feature_count = len(self.training_data.select_dtypes(include=[np.number]).columns)
            st.metric("Features", feature_count)
        
        # Data preview
        st.markdown("**Data Preview:**")
        st.dataframe(self.training_data.head(10), use_container_width=True)
        
        # Feature distribution
        if 'is_fraud' in self.training_data.columns:
            fig = px.histogram(
                self.training_data, 
                x='is_fraud', 
                title="Fraud Distribution",
                color_discrete_sequence=['#ef4444', '#10b981']
            )
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
    
    def start_training(self, *args):
        """
        Start model training
        """
        with st.spinner("🔄 Training models..."):
            try:
                # Update trainer configuration
                self.update_trainer_config(*args)
                
                # Create synthetic features
                data = self.trainer.create_synthetic_features(self.training_data)
                
                # Prepare features
                X, feature_columns = self.trainer.prepare_features(data)
                y = data['is_fraud'].values if 'is_fraud' in data.columns else np.zeros(len(data))
                
                # Train models
                supervised_results = self.trainer.train_supervised_models(X, y, args[4])
                anomaly_results = self.trainer.train_anomaly_models(X, args[5])
                ensemble_result = self.trainer.train_ensemble_model(X, y, supervised_results, anomaly_results)
                
                # Store results
                self.training_results = {
                    'supervised': supervised_results,
                    'anomaly': anomaly_results,
                    'ensemble': ensemble_result,
                    'feature_columns': feature_columns,
                    'timestamp': datetime.now().isoformat()
                }
                
                st.success("✅ Training completed successfully!")
                
            except Exception as e:
                st.error(f"❌ Training failed: {str(e)}")
    
    def update_trainer_config(self, use_rf, use_lr, use_svm, use_nn, use_if, use_ocsvm, use_dbscan, test_size, contamination):
        """
        Update trainer configuration based on user selection
        """
        # Update supervised models
        new_supervised = {}
        if use_rf:
            new_supervised['random_forest'] = self.trainer.supervised_models['random_forest']
        if use_lr:
            new_supervised['logistic_regression'] = self.trainer.supervised_models['logistic_regression']
        if use_svm:
            new_supervised['svm'] = self.trainer.supervised_models['svm']
        if use_nn:
            new_supervised['neural_network'] = self.trainer.supervised_models['neural_network']
        
        self.trainer.supervised_models = new_supervised
        
        # Update anomaly models
        new_anomaly = {}
        if use_if:
            new_anomaly['isolation_forest'] = self.trainer.anomaly_models['isolation_forest']
        if use_ocsvm:
            new_anomaly['one_class_svm'] = self.trainer.anomaly_models['one_class_svm']
        if use_dbscan:
            new_anomaly['dbscan'] = self.trainer.anomaly_models['dbscan']
        
        self.trainer.anomaly_models = new_anomaly
    
    def display_training_results(self):
        """
        Display training results
        """
        st.markdown("#### 📊 Training Results")
        
        # Supervised models results
        if self.training_results['supervised']:
            st.markdown("**Supervised Learning Models:**")
            
            supervised_data = []
            for name, result in self.training_results['supervised'].items():
                if 'error' not in result:
                    supervised_data.append({
                        'Model': name.replace('_', ' ').title(),
                        'Accuracy': f"{result['accuracy']:.3f}",
                        'AUC Score': f"{result['auc_score']:.3f}" if result['auc_score'] else "N/A",
                        'CV Mean': f"{result['cv_mean']:.3f}",
                        'CV Std': f"{result['cv_std']:.3f}"
                    })
            
            if supervised_data:
                df_supervised = pd.DataFrame(supervised_data)
                st.dataframe(df_supervised, use_container_width=True)
                
                # Accuracy comparison chart
                fig = px.bar(
                    df_supervised, 
                    x='Model', 
                    y='Accuracy',
                    title="Model Accuracy Comparison",
                    color='Accuracy',
                    color_continuous_scale='Viridis'
                )
                st.plotly_chart(fig, use_container_width=True)
        
        # Anomaly detection results
        if self.training_results['anomaly']:
            st.markdown("**Anomaly Detection Models:**")
            
            anomaly_data = []
            for name, result in self.training_results['anomaly'].items():
                if 'error' not in result:
                    anomaly_data.append({
                        'Model': name.replace('_', ' ').title(),
                        'Anomalies Detected': result['n_anomalies'],
                        'Anomaly Ratio': f"{result['anomaly_ratio']:.1%}"
                    })
            
            if anomaly_data:
                df_anomaly = pd.DataFrame(anomaly_data)
                st.dataframe(df_anomaly, use_container_width=True)
        
        # Ensemble results
        if self.training_results['ensemble']:
            st.markdown("**Ensemble Model:**")
            ensemble = self.training_results['ensemble']
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Accuracy", f"{ensemble['accuracy']:.3f}")
            with col2:
                st.metric("AUC Score", f"{ensemble['auc_score']:.3f}")
            with col3:
                st.metric("Model Type", "Ensemble")
        
        # Feature importance
        if hasattr(self.trainer, 'feature_importance') and self.trainer.feature_importance:
            st.markdown("**Feature Importance:**")
            
            for model_name, importance in self.trainer.feature_importance.items():
                if importance is not None:
                    st.markdown(f"**{model_name.replace('_', ' ').title()}:**")
                    
                    # Get top features
                    top_features = self.trainer.get_feature_importance(model_name, top_n=10)
                    if top_features:
                        fig = px.bar(
                            x=top_features['importance'],
                            y=top_features['feature_names'],
                            orientation='h',
                            title=f"Top 10 Features - {model_name.replace('_', ' ').title()}",
                            color=top_features['importance'],
                            color_continuous_scale='Blues'
                        )
                        fig.update_layout(yaxis={'categoryorder': 'total ascending'})
                        st.plotly_chart(fig, use_container_width=True)
    
    def save_trained_models(self):
        """
        Save trained models
        """
        if self.training_results is None:
            st.warning("⚠️ No trained models to save")
            return
        
        try:
            # Save models
            saved_models = []
            
            for model_type, model in self.trainer.trained_models.items():
                filepath = self.trainer.save_model(model_type, model)
                saved_models.append(filepath)
            
            # Save scalers
            for scaler_name, scaler in self.trainer.scalers.items():
                scaler_path = os.path.join(self.trainer.models_dir, f"scaler_{scaler_name}.joblib")
                import joblib
                joblib.dump(scaler, scaler_path)
                saved_models.append(scaler_path)
            
            st.success(f"✅ Saved {len(saved_models)} model files")
            
            # Display saved files
            st.markdown("**Saved Files:**")
            for filepath in saved_models:
                st.code(filepath)
                
        except Exception as e:
            st.error(f"❌ Error saving models: {str(e)}")
    
    def load_trained_models(self):
        """
        Load pre-trained models
        """
        st.markdown("#### 📥 Load Pre-trained Models")
        
        # List available models
        model_files = []
        if os.path.exists(self.trainer.models_dir):
            for file in os.listdir(self.trainer.models_dir):
                if file.endswith('.joblib'):
                    model_files.append(file)
        
        if model_files:
            selected_model = st.selectbox("Select Model:", model_files)
            
            if st.button("📂 Load Model"):
                try:
                    model_path = os.path.join(self.trainer.models_dir, selected_model)
                    model = self.trainer.load_model(model_path)
                    
                    # Determine model type from filename
                    if 'supervised' in selected_model:
                        self.trainer.trained_models['supervised'] = model
                    elif 'anomaly' in selected_model:
                        self.trainer.trained_models['anomaly'] = model
                    elif 'ensemble' in selected_model:
                        self.trainer.trained_models['ensemble'] = model
                    
                    st.success(f"✅ Loaded model: {selected_model}")
                    
                except Exception as e:
                    st.error(f"❌ Error loading model: {str(e)}")
        else:
            st.info("ℹ️ No pre-trained models found")
    
    def model_evaluation(self):
        """
        Model evaluation interface
        """
        st.markdown("#### 🔍 Model Evaluation")
        
        if self.training_results is None:
            st.warning("⚠️ No training results available")
            return
        
        # Test data upload
        test_file = st.file_uploader(
            "Upload Test Data (CSV):",
            type=['csv'],
            help="Upload test data to evaluate model performance"
        )
        
        if test_file is not None:
            try:
                test_data = pd.read_csv(test_file)
                st.success(f"✅ Loaded {len(test_data)} test samples")
                
                # Evaluate models
                if st.button("🔍 Evaluate Models"):
                    self.evaluate_models_on_test_data(test_data)
                    
            except Exception as e:
                st.error(f"❌ Error loading test data: {str(e)}")
    
    def evaluate_models_on_test_data(self, test_data):
        """
        Evaluate models on test data
        """
        with st.spinner("🔄 Evaluating models..."):
            try:
                # Prepare test data
                test_data = self.trainer.create_synthetic_features(test_data)
                X_test, _ = self.trainer.prepare_features(test_data)
                
                if 'is_fraud' in test_data.columns:
                    y_test = test_data['is_fraud'].values
                else:
                    y_test = None
                
                # Evaluate each trained model
                evaluation_results = {}
                
                for model_type, model in self.trainer.trained_models.items():
                    try:
                        predictions, scores = self.trainer.predict_fraud(X_test, model_type)
                        
                        evaluation_results[model_type] = {
                            'predictions': predictions,
                            'scores': scores,
                            'n_predictions': len(predictions)
                        }
                        
                        if y_test is not None:
                            from sklearn.metrics import accuracy_score, classification_report
                            accuracy = accuracy_score(y_test, predictions)
                            evaluation_results[model_type]['accuracy'] = accuracy
                            
                            # Classification report
                            report = classification_report(y_test, predictions, output_dict=True)
                            evaluation_results[model_type]['report'] = report
                        
                    except Exception as e:
                        st.warning(f"⚠️ Error evaluating {model_type}: {str(e)}")
                
                # Display results
                self.display_evaluation_results(evaluation_results, y_test)
                
            except Exception as e:
                st.error(f"❌ Evaluation failed: {str(e)}")
    
    def display_evaluation_results(self, results, y_test):
        """
        Display evaluation results
        """
        st.markdown("**Evaluation Results:**")
        
        # Summary table
        summary_data = []
        for model_type, result in results.items():
            summary_data.append({
                'Model': model_type.title(),
                'Predictions': result['n_predictions'],
                'Accuracy': f"{result.get('accuracy', 0):.3f}" if 'accuracy' in result else "N/A",
                'Fraud Detected': np.sum(result['predictions']),
                'Fraud Rate': f"{np.mean(result['predictions']):.1%}"
            })
        
        if summary_data:
            df_summary = pd.DataFrame(summary_data)
            st.dataframe(df_summary, use_container_width=True)
            
            # Visualization
            if len(summary_data) > 1:
                fig = px.bar(
                    df_summary, 
                    x='Model', 
                    y='Fraud Detected',
                    title="Fraud Detection Comparison",
                    color='Fraud Detected',
                    color_continuous_scale='Reds'
                )
                st.plotly_chart(fig, use_container_width=True)
        
        # Detailed reports
        if y_test is not None:
            st.markdown("**Detailed Classification Reports:**")
            
            for model_type, result in results.items():
                if 'report' in result:
                    st.markdown(f"**{model_type.title()}:**")
                    
                    # Convert report to DataFrame for better display
                    report_df = pd.DataFrame(result['report']).transpose()
                    st.dataframe(report_df, use_container_width=True)
