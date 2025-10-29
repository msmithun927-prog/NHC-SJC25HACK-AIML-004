import networkx as nx
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import json
from data_manager import VOXCRYPTDataManager

class VOXCRYPTRealTimeAnalytics:
    """Real-time analytics engine for VOXCRYPT fraud detection"""
    
    def __init__(self):
        self.data_manager = VOXCRYPTDataManager()
    
    def get_live_fraud_network(self) -> Dict[str, Any]:
        """Generate real-time fraud network from actual data"""
        entities = self.data_manager.get_fraud_entities()
        
        if not entities:
            return self._get_demo_network()
        
        # Create network from real entities
        G = nx.Graph()
        
        # Add nodes (entities)
        for entity in entities:
            G.add_node(
                entity['entity_name'],
                entity_type=entity['entity_type'],
                risk_level=entity['risk_level'],
                analysis_count=entity['analysis_count'],
                last_seen=entity['last_seen']
            )
        
        # Create connections based on analysis patterns
        analysis_history = self.data_manager.get_analysis_history(50)
        connections = self._find_entity_connections(analysis_history)
        
        # Add edges (connections)
        for connection in connections:
            G.add_edge(connection[0], connection[1], weight=connection[2])
        
        # Calculate network metrics
        metrics = {
            'total_entities': G.number_of_nodes(),
            'total_connections': G.number_of_edges(),
            'density': nx.density(G),
            'clustering_coefficient': nx.average_clustering(G),
            'connected_components': nx.number_connected_components(G)
        }
        
        # Get risk distribution
        risk_levels = [entity['risk_level'] for entity in entities]
        risk_distribution = {
            'low': risk_levels.count('low'),
            'medium': risk_levels.count('medium'),
            'high': risk_levels.count('high'),
            'critical': risk_levels.count('critical')
        }
        
        # Create visualization data
        pos = nx.spring_layout(G, k=1, iterations=50)
        
        # Prepare node data for visualization
        node_data = []
        for node in G.nodes():
            entity = next((e for e in entities if e['entity_name'] == node), {})
            node_data.append({
                'entity': node,
                'type': entity.get('entity_type', 'unknown'),
                'risk_level': entity.get('risk_level', 'medium'),
                'analysis_count': entity.get('analysis_count', 1),
                'x': pos[node][0],
                'y': pos[node][1]
            })
        
        return {
            'network_metrics': metrics,
            'risk_distribution': risk_distribution,
            'node_data': node_data,
            'edge_data': list(G.edges(data=True)),
            'is_real_data': True
        }
    
    def _find_entity_connections(self, analysis_history: List[Dict]) -> List[Tuple]:
        """Find connections between entities based on analysis patterns"""
        connections = []
        
        # Group analyses by session
        session_groups = {}
        for analysis in analysis_history:
            session_id = analysis.get('session_id', 'unknown')
            if session_id not in session_groups:
                session_groups[session_id] = []
            session_groups[session_id].append(analysis)
        
        # Find entities that appear in the same session
        for session_id, analyses in session_groups.items():
            if len(analyses) > 1:
                entities_in_session = set()
                for analysis in analyses:
                    # Extract entities from results
                    results = analysis.get('results', {})
                    if 'text_analysis' in results:
                        text_entities = results['text_analysis'].get('entities', [])
                        for entity in text_entities:
                            entities_in_session.add(entity.get('name', 'Unknown'))
                
                # Create connections between entities in same session
                entity_list = list(entities_in_session)
                for i in range(len(entity_list)):
                    for j in range(i + 1, len(entity_list)):
                        connections.append((entity_list[i], entity_list[j], 1))
        
        return connections
    
    def _get_demo_network(self) -> Dict[str, Any]:
        """Fallback demo network when no real data exists"""
        G = nx.Graph()
        
        # Add demo entities
        demo_entities = [
            ('Fraudster_A', 'person', 'high', 15),
            ('Suspicious_Org', 'organization', 'critical', 8),
            ('Location_X', 'location', 'medium', 5),
            ('Device_123', 'device', 'high', 12),
            ('Fraudster_B', 'person', 'medium', 3)
        ]
        
        for entity, entity_type, risk_level, count in demo_entities:
            G.add_node(entity, entity_type=entity_type, risk_level=risk_level, analysis_count=count)
        
        # Add demo connections
        G.add_edge('Fraudster_A', 'Suspicious_Org', weight=2)
        G.add_edge('Fraudster_A', 'Location_X', weight=1)
        G.add_edge('Suspicious_Org', 'Device_123', weight=3)
        G.add_edge('Fraudster_B', 'Location_X', weight=1)
        
        pos = nx.spring_layout(G, k=1, iterations=50)
        
        node_data = []
        for node in G.nodes():
            entity = next((e for e in demo_entities if e[0] == node), (node, 'unknown', 'medium', 1))
            node_data.append({
                'entity': node,
                'type': entity[1],
                'risk_level': entity[2],
                'analysis_count': entity[3],
                'x': pos[node][0],
                'y': pos[node][1]
            })
        
        return {
            'network_metrics': {
                'total_entities': G.number_of_nodes(),
                'total_connections': G.number_of_edges(),
                'density': nx.density(G),
                'clustering_coefficient': nx.average_clustering(G),
                'connected_components': nx.number_connected_components(G)
            },
            'risk_distribution': {
                'low': 0,
                'medium': 2,
                'high': 2,
                'critical': 1
            },
            'node_data': node_data,
            'edge_data': list(G.edges(data=True)),
            'is_real_data': False
        }
    
    def get_live_geographic_mapping(self) -> Dict[str, Any]:
        """Generate real-time geographic fraud mapping"""
        geo_data = self.data_manager.get_geographic_data()
        
        if not geo_data:
            return self._get_demo_geographic_data()
        
        # Convert to DataFrame for easier processing
        df = pd.DataFrame(geo_data)
        
        # Create interactive map
        fig = px.scatter_mapbox(
            df,
            lat='latitude',
            lon='longitude',
            size='fraud_count',
            color='risk_score',
            hover_name='location',
            hover_data=['fraud_count', 'risk_score'],
            color_continuous_scale='Reds',
            size_max=50,
            zoom=3,
            center={'lat': 39.8283, 'lon': -98.5795}  # Center of US
        )
        
        fig.update_layout(
            mapbox_style='open-street-map',
            title='Real-Time Fraud Geographic Distribution',
            height=600
        )
        
        # Calculate statistics
        stats = {
            'total_locations': len(df),
            'total_fraud_incidents': df['fraud_count'].sum(),
            'avg_risk_score': df['risk_score'].mean(),
            'highest_risk_location': df.loc[df['risk_score'].idxmax(), 'location'] if len(df) > 0 else 'N/A',
            'most_incidents_location': df.loc[df['fraud_count'].idxmax(), 'location'] if len(df) > 0 else 'N/A'
        }
        
        # Top risk cities
        top_cities = df.nlargest(10, 'fraud_count')[['location', 'fraud_count', 'risk_score']].to_dict('records')
        
        return {
            'map_figure': fig,
            'statistics': stats,
            'top_cities': top_cities,
            'is_real_data': True
        }
    
    def _get_demo_geographic_data(self) -> Dict[str, Any]:
        """Fallback demo geographic data"""
        demo_data = {
            'New York': {'lat': 40.7128, 'lon': -74.0060, 'fraud_count': 45, 'risk_score': 0.85},
            'Los Angeles': {'lat': 34.0522, 'lon': -118.2437, 'fraud_count': 32, 'risk_score': 0.72},
            'Chicago': {'lat': 41.8781, 'lon': -87.6298, 'fraud_count': 28, 'risk_score': 0.68},
            'Houston': {'lat': 29.7604, 'lon': -95.3698, 'fraud_count': 22, 'risk_score': 0.61},
            'Phoenix': {'lat': 33.4484, 'lon': -112.0740, 'fraud_count': 18, 'risk_score': 0.55}
        }
        
        df = pd.DataFrame([
            {
                'location': city,
                'latitude': data['lat'],
                'longitude': data['lon'],
                'fraud_count': data['fraud_count'],
                'risk_score': data['risk_score']
            }
            for city, data in demo_data.items()
        ])
        
        fig = px.scatter_mapbox(
            df,
            lat='latitude',
            lon='longitude',
            size='fraud_count',
            color='risk_score',
            hover_name='location',
            hover_data=['fraud_count', 'risk_score'],
            color_continuous_scale='Reds',
            size_max=50,
            zoom=3,
            center={'lat': 39.8283, 'lon': -98.5795}
        )
        
        fig.update_layout(
            mapbox_style='open-street-map',
            title='Demo Fraud Geographic Distribution',
            height=600
        )
        
        return {
            'map_figure': fig,
            'statistics': {
                'total_locations': len(df),
                'total_fraud_incidents': df['fraud_count'].sum(),
                'avg_risk_score': df['risk_score'].mean(),
                'highest_risk_location': 'New York',
                'most_incidents_location': 'New York'
            },
            'top_cities': df.nlargest(10, 'fraud_count')[['location', 'fraud_count', 'risk_score']].to_dict('records'),
            'is_real_data': False
        }
    
    def get_live_time_series_analysis(self) -> Dict[str, Any]:
        """Generate real-time time series analysis"""
        time_data = self.data_manager.get_time_series_data(30)
        
        if not time_data:
            return self._get_demo_time_series()
        
        # Convert to DataFrame
        df = pd.DataFrame(time_data)
        df['datetime'] = pd.to_datetime(df['date']) + pd.to_timedelta(df['hour'], unit='h')
        
        # Create fraud count over time plot
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(
            x=df['datetime'],
            y=df['fraud_count'],
            mode='lines+markers',
            name='Fraud Count',
            line=dict(color='red', width=2)
        ))
        
        fig1.update_layout(
            title='Fraud Incidents Over Time (Real Data)',
            xaxis_title='Date',
            yaxis_title='Fraud Count',
            height=400
        )
        
        # Create risk score over time plot
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(
            x=df['datetime'],
            y=df['avg_risk_score'],
            mode='lines+markers',
            name='Average Risk Score',
            line=dict(color='orange', width=2)
        ))
        
        fig2.update_layout(
            title='Average Risk Score Over Time (Real Data)',
            xaxis_title='Date',
            yaxis_title='Risk Score',
            height=400
        )
        
        # Calculate trends
        if len(df) > 1:
            fraud_trend = np.polyfit(range(len(df)), df['fraud_count'], 1)[0]
            risk_trend = np.polyfit(range(len(df)), df['avg_risk_score'], 1)[0]
        else:
            fraud_trend = 0
            risk_trend = 0
        
        # Weekly pattern analysis
        df['day_of_week'] = df['datetime'].dt.day_name()
        weekly_pattern = df.groupby('day_of_week')['fraud_count'].mean().to_dict()
        
        return {
            'fraud_timeline_figure': fig1,
            'risk_timeline_figure': fig2,
            'trends': {
                'fraud_trend': fraud_trend,
                'risk_trend': risk_trend,
                'fraud_trend_direction': 'increasing' if fraud_trend > 0 else 'decreasing',
                'risk_trend_direction': 'increasing' if risk_trend > 0 else 'decreasing'
            },
            'weekly_pattern': weekly_pattern,
            'is_real_data': True
        }
    
    def _get_demo_time_series(self) -> Dict[str, Any]:
        """Fallback demo time series data"""
        # Generate 30 days of demo data
        dates = pd.date_range(start=datetime.now() - timedelta(days=30), end=datetime.now(), freq='D')
        
        # Generate realistic fraud patterns
        np.random.seed(42)
        fraud_counts = np.random.poisson(5, len(dates)) + np.random.randint(0, 10, len(dates))
        risk_scores = np.random.beta(2, 5, len(dates)) + 0.1
        
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(
            x=dates,
            y=fraud_counts,
            mode='lines+markers',
            name='Fraud Count',
            line=dict(color='red', width=2)
        ))
        
        fig1.update_layout(
            title='Demo Fraud Incidents Over Time',
            xaxis_title='Date',
            yaxis_title='Fraud Count',
            height=400
        )
        
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(
            x=dates,
            y=risk_scores,
            mode='lines+markers',
            name='Average Risk Score',
            line=dict(color='orange', width=2)
        ))
        
        fig2.update_layout(
            title='Demo Average Risk Score Over Time',
            xaxis_title='Date',
            yaxis_title='Risk Score',
            height=400
        )
        
        # Demo weekly pattern
        weekly_pattern = {
            'Monday': 6.2,
            'Tuesday': 5.8,
            'Wednesday': 7.1,
            'Thursday': 6.9,
            'Friday': 8.3,
            'Saturday': 4.7,
            'Sunday': 3.2
        }
        
        return {
            'fraud_timeline_figure': fig1,
            'risk_timeline_figure': fig2,
            'trends': {
                'fraud_trend': 0.05,
                'risk_trend': -0.02,
                'fraud_trend_direction': 'increasing',
                'risk_trend_direction': 'decreasing'
            },
            'weekly_pattern': weekly_pattern,
            'is_real_data': False
        }
    
    def get_live_ml_training_data(self) -> Dict[str, Any]:
        """Get real data for ML training interface"""
        analysis_history = self.data_manager.get_analysis_history(1000)
        
        if not analysis_history:
            return self._get_demo_ml_data()
        
        # Convert to training format
        training_data = []
        for analysis in analysis_history:
            features = {
                'risk_score': analysis.get('risk_score', 0.0),
                'fraud_probability': analysis.get('fraud_probability', 0.0),
                'analysis_type': 1 if analysis.get('analysis_type') == 'multimodal' else 0,
                'has_text': 1 if 'text' in str(analysis.get('input_data', {})) else 0,
                'has_audio': 1 if 'audio' in str(analysis.get('input_data', {})) else 0,
                'has_image': 1 if 'image' in str(analysis.get('input_data', {})) else 0
            }
            
            # Extract additional features from results
            results = analysis.get('results', {})
            if 'text_analysis' in results:
                text_analysis = results['text_analysis']
                features.update({
                    'text_risk_score': text_analysis.get('risk_score', 0.0),
                    'sentiment_score': text_analysis.get('sentiment_score', 0.0),
                    'entity_count': len(text_analysis.get('entities', []))
                })
            
            if 'audio_analysis' in results:
                audio_analysis = results['audio_analysis']
                features.update({
                    'vocal_stress_score': audio_analysis.get('vocal_stress_score', 0.0),
                    'voice_spoofing_score': audio_analysis.get('voice_spoofing_score', 0.0)
                })
            
            if 'image_analysis' in results:
                image_analysis = results['image_analysis']
                features.update({
                    'forgery_indicator': image_analysis.get('forgery_indicator', 0.0),
                    'deepfake_score': image_analysis.get('deepfake_score', 0.0)
                })
            
            # Target variable (fraud detected)
            target = 1 if analysis.get('fraud_probability', 0) > 0.5 else 0
            
            training_data.append({**features, 'fraud_detected': target})
        
        df = pd.DataFrame(training_data)
        
        return {
            'training_data': df,
            'feature_columns': [col for col in df.columns if col != 'fraud_detected'],
            'target_column': 'fraud_detected',
            'data_size': len(df),
            'is_real_data': True
        }
    
    def _get_demo_ml_data(self) -> Dict[str, Any]:
        """Fallback demo ML training data"""
        np.random.seed(42)
        n_samples = 1000
        
        # Generate demo features
        data = {
            'risk_score': np.random.beta(2, 5, n_samples),
            'fraud_probability': np.random.beta(2, 5, n_samples),
            'analysis_type': np.random.randint(0, 2, n_samples),
            'has_text': np.random.randint(0, 2, n_samples),
            'has_audio': np.random.randint(0, 2, n_samples),
            'has_image': np.random.randint(0, 2, n_samples),
            'text_risk_score': np.random.beta(2, 5, n_samples),
            'sentiment_score': np.random.normal(0, 1, n_samples),
            'entity_count': np.random.poisson(3, n_samples),
            'vocal_stress_score': np.random.beta(2, 5, n_samples),
            'voice_spoofing_score': np.random.beta(2, 5, n_samples),
            'forgery_indicator': np.random.beta(2, 5, n_samples),
            'deepfake_score': np.random.beta(2, 5, n_samples)
        }
        
        # Generate target based on features
        fraud_prob = (
            data['risk_score'] * 0.3 +
            data['fraud_probability'] * 0.3 +
            data['text_risk_score'] * 0.2 +
            data['vocal_stress_score'] * 0.1 +
            data['voice_spoofing_score'] * 0.1
        )
        
        data['fraud_detected'] = (fraud_prob > 0.5).astype(int)
        
        df = pd.DataFrame(data)
        
        return {
            'training_data': df,
            'feature_columns': [col for col in df.columns if col != 'fraud_detected'],
            'target_column': 'fraud_detected',
            'data_size': len(df),
            'is_real_data': False
        }
    
    def get_live_analytics_summary(self) -> Dict[str, Any]:
        """Get comprehensive live analytics summary"""
        summary = self.data_manager.get_analytics_summary()
        
        # Add real-time indicators
        summary.update({
            'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'data_freshness': 'Real-time' if summary['total_analyses'] > 0 else 'Demo',
            'system_status': 'Active',
            'alerts_count': summary['high_risk_analyses']
        })
        
        return summary
