"""
Advanced 3D Visualization Dashboard for VOXCRYPT
Interactive 3D fraud networks, threat landscapes, and real-time analytics
"""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import json

class AdvancedVisualization:
    """
    Advanced 3D visualization components for VOXCRYPT
    """
    
    def __init__(self):
        self.color_schemes = {
            'fraud': ['#FF6B6B', '#FF8E8E', '#FFB1B1', '#FFD4D4'],
            'threat': ['#4ECDC4', '#7EDDDD', '#A8EDED', '#D3F7F7'],
            'risk': ['#45B7D1', '#6BC5D8', '#91D3DF', '#B7E1E6'],
            'success': ['#96CEB4', '#A8D5C4', '#BBDCD4', '#CEE3E4']
        }
    
    def create_3d_fraud_network(self, fraud_data):
        """
        Create 3D fraud network visualization
        """
        # Generate 3D network data
        nodes, edges = self._generate_3d_network_data(fraud_data)
        
        fig = go.Figure()
        
        # Add edges
        for edge in edges:
            source_node = next(n for n in nodes if n['id'] == edge['source'])
            target_node = next(n for n in nodes if n['id'] == edge['target'])
            
            fig.add_trace(go.Scatter3d(
                x=[source_node['x'], target_node['x']],
                y=[source_node['y'], target_node['y']],
                z=[source_node['z'], target_node['z']],
                mode='lines',
                line=dict(
                    color=edge['color'],
                    width=edge['width']
                ),
                showlegend=False,
                hoverinfo='none'
            ))
        
        # Add nodes
        for node in nodes:
            fig.add_trace(go.Scatter3d(
                x=[node['x']],
                y=[node['y']],
                z=[node['z']],
                mode='markers',
                marker=dict(
                    size=node['size'],
                    color=node['color'],
                    opacity=node['opacity'],
                    line=dict(width=2, color='white')
                ),
                text=node['label'],
                hovertemplate=f"<b>{node['label']}</b><br>" +
                            f"Type: {node['type']}<br>" +
                            f"Risk: {node['risk_level']}<br>" +
                            f"Connections: {node['connections']}<extra></extra>",
                name=node['type']
            ))
        
        fig.update_layout(
            title='3D Fraud Network Analysis',
            scene=dict(
                xaxis_title='Network Dimension X',
                yaxis_title='Network Dimension Y',
                zaxis_title='Network Dimension Z',
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            showlegend=True,
            height=600
        )
        
        return fig
    
    def _generate_3d_network_data(self, fraud_data):
        """
        Generate 3D network data from fraud analysis
        """
        nodes = []
        edges = []
        
        # Create nodes for different entities
        entity_types = ['user', 'transaction', 'device', 'location', 'account']
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57']
        
        for i, entity_type in enumerate(entity_types):
            for j in range(np.random.randint(3, 8)):  # 3-7 nodes per type
                node = {
                    'id': f"{entity_type}_{j}",
                    'type': entity_type,
                    'x': np.random.uniform(-10, 10),
                    'y': np.random.uniform(-10, 10),
                    'z': np.random.uniform(-10, 10),
                    'size': np.random.uniform(10, 30),
                    'color': colors[i],
                    'opacity': np.random.uniform(0.7, 1.0),
                    'risk_level': np.random.choice(['Low', 'Medium', 'High', 'Critical']),
                    'connections': np.random.randint(1, 10),
                    'label': f"{entity_type.title()} {j}"
                }
                nodes.append(node)
        
        # Create edges between nodes
        for i in range(len(nodes)):
            for j in range(i+1, len(nodes)):
                if np.random.random() > 0.7:  # 30% chance of connection
                    edge = {
                        'source': nodes[i]['id'],
                        'target': nodes[j]['id'],
                        'color': 'rgba(128,128,128,0.5)',
                        'width': np.random.uniform(1, 5)
                    }
                    edges.append(edge)
        
        return nodes, edges
    
    def create_threat_landscape_3d(self, threat_data):
        """
        Create 3D threat landscape visualization
        """
        # Generate threat landscape data
        threats = self._generate_threat_landscape_data(threat_data)
        
        fig = go.Figure()
        
        # Create 3D surface for threat landscape
        x = np.linspace(-10, 10, 20)
        y = np.linspace(-10, 10, 20)
        X, Y = np.meshgrid(x, y)
        Z = np.sin(np.sqrt(X**2 + Y**2)) * np.exp(-0.1 * (X**2 + Y**2))
        
        # Add threat landscape surface
        fig.add_trace(go.Surface(
            x=X, y=Y, z=Z,
            colorscale='Reds',
            opacity=0.6,
            name='Threat Landscape'
        ))
        
        # Add threat points
        for threat in threats:
            fig.add_trace(go.Scatter3d(
                x=[threat['x']],
                y=[threat['y']],
                z=[threat['z']],
                mode='markers',
                marker=dict(
                    size=threat['size'],
                    color=threat['color'],
                    opacity=0.8,
                    symbol='diamond'
                ),
                text=threat['label'],
                hovertemplate=f"<b>{threat['label']}</b><br>" +
                            f"Severity: {threat['severity']}<br>" +
                            f"Type: {threat['type']}<br>" +
                            f"Confidence: {threat['confidence']:.2f}<extra></extra>",
                name=threat['type']
            ))
        
        fig.update_layout(
            title='3D Threat Landscape',
            scene=dict(
                xaxis_title='Threat Dimension X',
                yaxis_title='Threat Dimension Y',
                zaxis_title='Threat Intensity',
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            height=600
        )
        
        return fig
    
    def _generate_threat_landscape_data(self, threat_data):
        """
        Generate threat landscape data
        """
        threats = []
        threat_types = ['phishing', 'malware', 'social_engineering', 'financial_fraud']
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
        
        for i, threat_type in enumerate(threat_types):
            for j in range(np.random.randint(5, 15)):  # 5-14 threats per type
                threat = {
                    'x': np.random.uniform(-8, 8),
                    'y': np.random.uniform(-8, 8),
                    'z': np.random.uniform(0, 5),
                    'size': np.random.uniform(8, 20),
                    'color': colors[i],
                    'type': threat_type,
                    'severity': np.random.choice(['Low', 'Medium', 'High', 'Critical']),
                    'confidence': np.random.uniform(0.6, 0.95),
                    'label': f"{threat_type.title()} Threat {j}"
                }
                threats.append(threat)
        
        return threats
    
    def create_real_time_analytics_dashboard(self, analytics_data):
        """
        Create real-time analytics dashboard
        """
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Real-time Risk Meter', 'Threat Detection Timeline', 
                          'Fraud Pattern Heatmap', 'System Performance'),
            specs=[[{'type': 'indicator'}, {'type': 'scatter'}],
                   [{'type': 'heatmap'}, {'type': 'bar'}]]
        )
        
        # Real-time Risk Meter
        risk_score = analytics_data.get('risk_score', 0.65)
        fig.add_trace(go.Indicator(
            mode="gauge+number+delta",
            value=risk_score * 100,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Real-time Risk Score"},
            delta={'reference': 50},
            gauge={'axis': {'range': [None, 100]},
                   'bar': {'color': "darkblue"},
                   'steps': [{'range': [0, 30], 'color': "lightgray"},
                            {'range': [30, 70], 'color': "yellow"}],
                   'threshold': {'line': {'color': "red", 'width': 4},
                               'thickness': 0.75, 'value': 80}}
        ), row=1, col=1)
        
        # Threat Detection Timeline
        timeline_data = self._generate_timeline_data()
        fig.add_trace(go.Scatter(
            x=timeline_data['time'],
            y=timeline_data['threats'],
            mode='lines+markers',
            name='Threats Detected',
            line=dict(color='red', width=3)
        ), row=1, col=2)
        
        # Fraud Pattern Heatmap
        heatmap_data = self._generate_heatmap_data()
        fig.add_trace(go.Heatmap(
            z=heatmap_data['values'],
            x=heatmap_data['x_labels'],
            y=heatmap_data['y_labels'],
            colorscale='Reds',
            name='Fraud Patterns'
        ), row=2, col=1)
        
        # System Performance
        performance_data = self._generate_performance_data()
        fig.add_trace(go.Bar(
            x=performance_data['metrics'],
            y=performance_data['values'],
            marker_color=['green', 'blue', 'orange', 'red'],
            name='Performance Metrics'
        ), row=2, col=2)
        
        fig.update_layout(
            title="VOXCRYPT Real-time Analytics Dashboard",
            height=800,
            showlegend=True
        )
        
        return fig
    
    def _generate_timeline_data(self):
        """
        Generate timeline data for threat detection
        """
        time_points = pd.date_range(start=datetime.now() - timedelta(hours=24), 
                                  end=datetime.now(), freq='H')
        threats = np.random.poisson(3, len(time_points))  # Poisson distribution for threats
        
        return {
            'time': time_points,
            'threats': threats
        }
    
    def _generate_heatmap_data(self):
        """
        Generate heatmap data for fraud patterns
        """
        patterns = ['Phishing', 'Social Engineering', 'Financial Fraud', 'Identity Theft']
        time_periods = ['00-06', '06-12', '12-18', '18-24']
        
        values = np.random.uniform(0, 1, (len(patterns), len(time_periods)))
        
        return {
            'values': values,
            'x_labels': time_periods,
            'y_labels': patterns
        }
    
    def _generate_performance_data(self):
        """
        Generate system performance data
        """
        metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
        values = [0.92, 0.88, 0.85, 0.86]
        
        return {
            'metrics': metrics,
            'values': values
        }
    
    def create_quantum_security_visualization(self, quantum_data):
        """
        Create quantum security visualization
        """
        fig = go.Figure()
        
        # Create quantum entanglement network
        nodes = self._generate_quantum_nodes(quantum_data)
        edges = self._generate_quantum_edges(nodes)
        
        # Add quantum entanglement edges
        for edge in edges:
            source_node = next(n for n in nodes if n['id'] == edge['source'])
            target_node = next(n for n in nodes if n['id'] == edge['target'])
            
            fig.add_trace(go.Scatter3d(
                x=[source_node['x'], target_node['x']],
                y=[source_node['y'], target_node['y']],
                z=[source_node['z'], target_node['z']],
                mode='lines',
                line=dict(
                    color='rgba(0,255,255,0.6)',
                    width=edge['width']
                ),
                showlegend=False,
                hoverinfo='none'
            ))
        
        # Add quantum nodes
        for node in nodes:
            fig.add_trace(go.Scatter3d(
                x=[node['x']],
                y=[node['y']],
                z=[node['z']],
                mode='markers',
                marker=dict(
                    size=node['size'],
                    color=node['color'],
                    opacity=node['opacity'],
                    symbol='diamond',
                    line=dict(width=2, color='white')
                ),
                text=node['label'],
                hovertemplate=f"<b>{node['label']}</b><br>" +
                            f"Quantum State: {node['quantum_state']}<br>" +
                            f"Entanglement: {node['entanglement']:.2f}<br>" +
                            f"Coherence: {node['coherence']:.2f}<extra></extra>",
                name=node['type']
            ))
        
        fig.update_layout(
            title='Quantum Security Network',
            scene=dict(
                xaxis_title='Quantum Dimension X',
                yaxis_title='Quantum Dimension Y',
                zaxis_title='Quantum Dimension Z',
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            height=600
        )
        
        return fig
    
    def _generate_quantum_nodes(self, quantum_data):
        """
        Generate quantum network nodes
        """
        nodes = []
        quantum_types = ['quantum_processor', 'entanglement_node', 'coherence_monitor', 'quantum_gate']
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
        
        for i, qtype in enumerate(quantum_types):
            for j in range(np.random.randint(3, 6)):  # 3-5 nodes per type
                node = {
                    'id': f"{qtype}_{j}",
                    'type': qtype,
                    'x': np.random.uniform(-8, 8),
                    'y': np.random.uniform(-8, 8),
                    'z': np.random.uniform(-8, 8),
                    'size': np.random.uniform(15, 25),
                    'color': colors[i],
                    'opacity': np.random.uniform(0.8, 1.0),
                    'quantum_state': np.random.choice(['|0⟩', '|1⟩', '|+⟩', '|-⟩']),
                    'entanglement': np.random.uniform(0.7, 1.0),
                    'coherence': np.random.uniform(0.8, 1.0),
                    'label': f"{qtype.replace('_', ' ').title()} {j}"
                }
                nodes.append(node)
        
        return nodes
    
    def _generate_quantum_edges(self, nodes):
        """
        Generate quantum entanglement edges
        """
        edges = []
        
        for i in range(len(nodes)):
            for j in range(i+1, len(nodes)):
                if np.random.random() > 0.6:  # 40% chance of entanglement
                    edge = {
                        'source': nodes[i]['id'],
                        'target': nodes[j]['id'],
                        'width': np.random.uniform(2, 6)
                    }
                    edges.append(edge)
        
        return edges
    
    def create_behavioral_biometrics_visualization(self, behavioral_data):
        """
        Create behavioral biometrics visualization
        """
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Keystroke Dynamics', 'Mouse Patterns', 
                          'Navigation Behavior', 'Behavioral Score'),
            specs=[[{'type': 'scatter'}, {'type': 'scatter'}],
                   [{'type': 'bar'}, {'type': 'indicator'}]]
        )
        
        # Keystroke Dynamics
        keystroke_data = self._generate_keystroke_data()
        fig.add_trace(go.Scatter(
            x=keystroke_data['time'],
            y=keystroke_data['pressure'],
            mode='lines+markers',
            name='Keystroke Pressure',
            line=dict(color='blue', width=2)
        ), row=1, col=1)
        
        # Mouse Patterns
        mouse_data = self._generate_mouse_data()
        fig.add_trace(go.Scatter(
            x=mouse_data['x'],
            y=mouse_data['y'],
            mode='markers+lines',
            name='Mouse Movement',
            line=dict(color='red', width=1),
            marker=dict(size=4)
        ), row=1, col=2)
        
        # Navigation Behavior
        nav_data = self._generate_navigation_data()
        fig.add_trace(go.Bar(
            x=nav_data['pages'],
            y=nav_data['time_spent'],
            marker_color='green',
            name='Time per Page'
        ), row=2, col=1)
        
        # Behavioral Score
        behavioral_score = behavioral_data.get('overall_score', 0.75)
        fig.add_trace(go.Indicator(
            mode="gauge+number",
            value=behavioral_score * 100,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Behavioral Score"},
            gauge={'axis': {'range': [None, 100]},
                   'bar': {'color': "darkgreen"},
                   'steps': [{'range': [0, 50], 'color': "lightgray"},
                            {'range': [50, 80], 'color': "yellow"}],
                   'threshold': {'line': {'color': "red", 'width': 4},
                               'thickness': 0.75, 'value': 90}}
        ), row=2, col=2)
        
        fig.update_layout(
            title="Behavioral Biometrics Analysis",
            height=600,
            showlegend=True
        )
        
        return fig
    
    def _generate_keystroke_data(self):
        """
        Generate keystroke dynamics data
        """
        time_points = np.linspace(0, 10, 100)
        pressure = np.sin(time_points) * 0.5 + 0.5 + np.random.normal(0, 0.1, 100)
        
        return {
            'time': time_points,
            'pressure': pressure
        }
    
    def _generate_mouse_data(self):
        """
        Generate mouse movement data
        """
        t = np.linspace(0, 4*np.pi, 100)
        x = np.cos(t) * (1 + 0.1 * np.random.randn(100))
        y = np.sin(t) * (1 + 0.1 * np.random.randn(100))
        
        return {
            'x': x,
            'y': y
        }
    
    def _generate_navigation_data(self):
        """
        Generate navigation behavior data
        """
        pages = ['Home', 'Login', 'Dashboard', 'Settings', 'Profile', 'Help']
        time_spent = np.random.uniform(10, 120, len(pages))
        
        return {
            'pages': pages,
            'time_spent': time_spent
        }
    
    def create_blockchain_visualization(self, blockchain_data):
        """
        Create blockchain visualization
        """
        fig = go.Figure()
        
        # Generate blockchain data
        blocks = self._generate_blockchain_data(blockchain_data)
        
        # Create blockchain visualization
        for i, block in enumerate(blocks):
            # Block rectangle
            fig.add_trace(go.Scatter(
                x=[i, i+1, i+1, i, i],
                y=[0, 0, 1, 1, 0],
                mode='lines',
                fill='toself',
                fillcolor=block['color'],
                line=dict(color='black', width=2),
                name=f"Block {i}",
                hovertemplate=f"<b>Block {i}</b><br>" +
                            f"Hash: {block['hash'][:16]}...<br>" +
                            f"Transactions: {block['transactions']}<br>" +
                            f"Timestamp: {block['timestamp']}<extra></extra>",
                showlegend=False
            ))
            
            # Block number
            fig.add_trace(go.Scatter(
                x=[i+0.5],
                y=[0.5],
                mode='text',
                text=[str(i)],
                textfont=dict(size=12, color='white'),
                showlegend=False,
                hoverinfo='skip'
            ))
            
            # Connection to next block
            if i < len(blocks) - 1:
                fig.add_trace(go.Scatter(
                    x=[i+1, i+1],
                    y=[0.5, 1.5],
                    mode='lines',
                    line=dict(color='gray', width=2),
                    showlegend=False,
                    hoverinfo='skip'
                ))
        
        fig.update_layout(
            title="Blockchain Audit Trail",
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            height=400,
            showlegend=False
        )
        
        return fig
    
    def _generate_blockchain_data(self, blockchain_data):
        """
        Generate blockchain data
        """
        blocks = []
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57']
        
        for i in range(10):  # 10 blocks
            block = {
                'index': i,
                'hash': f"block_{i}_{np.random.randint(1000, 9999)}",
                'transactions': np.random.randint(1, 10),
                'timestamp': (datetime.now() - timedelta(hours=i)).isoformat(),
                'color': colors[i % len(colors)]
            }
            blocks.append(block)
        
        return blocks
