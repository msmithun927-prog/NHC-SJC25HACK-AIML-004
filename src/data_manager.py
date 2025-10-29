import json
import sqlite3
import pandas as pd
from datetime import datetime, timedelta
import os
import time
from typing import Dict, List, Any, Optional
import hashlib
import numpy as np

class VOXCRYPTDataManager:
    """Manages all VOXCRYPT analysis data for real-time analytics"""
    
    def __init__(self, db_path: str = "data/voxcrypt_analytics.db"):
        self.db_path = db_path
        self.ensure_data_directory()
        self.init_database()
    
    def _safe_json_serialize(self, obj):
        """Safely serialize objects to JSON, handling numpy types and other non-serializable objects"""
        def convert_numpy_types(item):
            if isinstance(item, np.integer):
                return int(item)
            elif isinstance(item, np.floating):
                return float(item)
            elif isinstance(item, np.ndarray):
                return item.tolist()
            elif isinstance(item, dict):
                return {key: convert_numpy_types(value) for key, value in item.items()}
            elif isinstance(item, list):
                return [convert_numpy_types(element) for element in item]
            else:
                return item
        
        try:
            return json.dumps(convert_numpy_types(obj), default=str)
        except Exception as e:
            print(f"JSON serialization error: {e}")
            return json.dumps({"error": "Serialization failed", "type": str(type(obj))})
    
    def ensure_data_directory(self):
        """Ensure data directory exists"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
    
    def init_database(self):
        """Initialize SQLite database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Analysis results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analysis_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                session_id TEXT,
                analysis_type TEXT,  -- 'text', 'audio', 'image', 'multimodal'
                input_data TEXT,     -- JSON of input data
                results TEXT,        -- JSON of analysis results
                risk_score REAL,
                fraud_probability REAL,
                blockchain_hash TEXT,
                location TEXT,
                user_agent TEXT
            )
        ''')
        
        # Fraud entities table for network analysis
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS fraud_entities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                entity_name TEXT,
                entity_type TEXT,  -- 'person', 'organization', 'location', 'device'
                risk_level TEXT,   -- 'low', 'medium', 'high', 'critical'
                first_seen DATETIME,
                last_seen DATETIME,
                analysis_count INTEGER DEFAULT 1,
                metadata TEXT      -- JSON of additional data
            )
        ''')
        
        # Geographic data table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS geographic_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                location TEXT,
                latitude REAL,
                longitude REAL,
                fraud_count INTEGER DEFAULT 1,
                risk_score REAL,
                last_updated DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Time series data table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS time_series_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE,
                hour INTEGER,
                fraud_count INTEGER DEFAULT 0,
                avg_risk_score REAL,
                total_analyses INTEGER DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def store_analysis_result(self, analysis_data: Dict[str, Any]) -> str:
        """Store analysis result in database"""
        max_retries = 3
        retry_delay = 0.1
        
        for attempt in range(max_retries):
            try:
                conn = sqlite3.connect(self.db_path, timeout=30.0)
                conn.execute("PRAGMA journal_mode=WAL")  # Enable WAL mode for better concurrency
                cursor = conn.cursor()
                break
            except sqlite3.OperationalError as e:
                if "database is locked" in str(e) and attempt < max_retries - 1:
                    print(f"Database locked, retrying in {retry_delay}s... (attempt {attempt + 1})")
                    time.sleep(retry_delay)
                    retry_delay *= 2
                    continue
                else:
                    print(f"Database connection failed after {max_retries} attempts: {e}")
                    return "ERROR_DB_LOCKED"
        
        # Generate unique session ID if not provided
        session_id = analysis_data.get('session_id', self._generate_session_id())
        
        # Insert analysis result
        cursor.execute('''
            INSERT INTO analysis_results 
            (session_id, analysis_type, input_data, results, risk_score, 
             fraud_probability, blockchain_hash, location, user_agent)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            session_id,
            analysis_data.get('analysis_type', 'unknown'),
            self._safe_json_serialize(analysis_data.get('input_data', {})),
            self._safe_json_serialize(analysis_data.get('results', {})),
            analysis_data.get('risk_score', 0.0),
            analysis_data.get('fraud_probability', 0.0),
            analysis_data.get('blockchain_hash', ''),
            analysis_data.get('location', ''),
            analysis_data.get('user_agent', '')
        ))
        
        try:
            # Extract and store entities for network analysis
            self._extract_and_store_entities(analysis_data, session_id)
            
            # Update geographic data
            self._update_geographic_data(analysis_data)
            
            # Update time series data
            self._update_time_series_data(analysis_data)
            
            conn.commit()
            return session_id
            
        except Exception as e:
            print(f"Error storing analysis result: {e}")
            conn.rollback()
            return "ERROR_STORAGE_FAILED"
        finally:
            conn.close()
    
    def _generate_session_id(self) -> str:
        """Generate unique session ID"""
        return hashlib.md5(f"{datetime.now()}_{os.urandom(8)}".encode()).hexdigest()[:16]
    
    def _extract_and_store_entities(self, analysis_data: Dict[str, Any], session_id: str):
        """Extract entities from analysis for network analysis"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Extract entities from text analysis
        if 'text_analysis' in analysis_data.get('results', {}):
            text_results = analysis_data['results']['text_analysis']
            if 'entities' in text_results:
                for entity in text_results['entities']:
                    self._store_entity(entity, session_id)
        
        # Extract entities from audio analysis
        if 'audio_analysis' in analysis_data.get('results', {}):
            audio_results = analysis_data['results']['audio_analysis']
            if 'speaker_info' in audio_results:
                speaker = audio_results['speaker_info']
                entity = {
                    'name': speaker.get('speaker_id', 'Unknown Speaker'),
                    'type': 'person',
                    'risk_level': 'high' if audio_results.get('voice_spoofing_score', 0) > 0.7 else 'medium'
                }
                self._store_entity(entity, session_id)
        
        conn.close()
    
    def _store_entity(self, entity: Dict[str, Any], session_id: str):
        """Store individual entity"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Check if entity exists
        cursor.execute('SELECT id, analysis_count FROM fraud_entities WHERE entity_name = ?', 
                      (entity['name'],))
        result = cursor.fetchone()
        
        if result:
            # Update existing entity
            entity_id, count = result
            cursor.execute('''
                UPDATE fraud_entities 
                SET analysis_count = ?, last_seen = CURRENT_TIMESTAMP,
                    risk_level = ?, metadata = ?
                WHERE id = ?
            ''', (count + 1, entity.get('risk_level', 'medium'), 
                  self._safe_json_serialize(entity.get('metadata', {})), entity_id))
        else:
            # Insert new entity
            cursor.execute('''
                INSERT INTO fraud_entities 
                (entity_name, entity_type, risk_level, first_seen, last_seen, metadata)
                VALUES (?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP, ?)
            ''', (entity['name'], entity.get('type', 'unknown'), 
                  entity.get('risk_level', 'medium'), self._safe_json_serialize(entity.get('metadata', {}))))
        
        conn.commit()
        conn.close()
    
    def _update_geographic_data(self, analysis_data: Dict[str, Any]):
        """Update geographic fraud data"""
        location = analysis_data.get('location', 'Unknown')
        if location == 'Unknown':
            return
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Check if location exists
        cursor.execute('SELECT id, fraud_count FROM geographic_data WHERE location = ?', (location,))
        result = cursor.fetchone()
        
        if result:
            # Update existing location
            location_id, count = result
            cursor.execute('''
                UPDATE geographic_data 
                SET fraud_count = ?, risk_score = ?, last_updated = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (count + 1, analysis_data.get('risk_score', 0.0), location_id))
        else:
            # Insert new location (with dummy coordinates for demo)
            coords = self._get_location_coordinates(location)
            cursor.execute('''
                INSERT INTO geographic_data 
                (location, latitude, longitude, fraud_count, risk_score)
                VALUES (?, ?, ?, 1, ?)
            ''', (location, coords[0], coords[1], analysis_data.get('risk_score', 0.0)))
        
        conn.commit()
        conn.close()
    
    def _get_location_coordinates(self, location: str) -> tuple:
        """Get coordinates for location (demo data)"""
        # Demo coordinates for common locations
        coords_map = {
            'New York': (40.7128, -74.0060),
            'Los Angeles': (34.0522, -118.2437),
            'Chicago': (41.8781, -87.6298),
            'Houston': (29.7604, -95.3698),
            'Phoenix': (33.4484, -112.0740),
            'Philadelphia': (39.9526, -75.1652),
            'San Antonio': (29.4241, -98.4936),
            'San Diego': (32.7157, -117.1611),
            'Dallas': (32.7767, -96.7970),
            'San Jose': (37.3382, -121.8863)
        }
        return coords_map.get(location, (0.0, 0.0))
    
    def _update_time_series_data(self, analysis_data: Dict[str, Any]):
        """Update time series fraud data"""
        now = datetime.now()
        date = now.date()
        hour = now.hour
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Check if time slot exists
        cursor.execute('SELECT id, fraud_count, total_analyses FROM time_series_data WHERE date = ? AND hour = ?', 
                      (date, hour))
        result = cursor.fetchone()
        
        if result:
            # Update existing time slot
            time_id, fraud_count, total_analyses = result
            new_fraud_count = fraud_count + (1 if analysis_data.get('fraud_probability', 0) > 0.5 else 0)
            new_total = total_analyses + 1
            new_avg_risk = ((analysis_data.get('risk_score', 0.0) + (result[2] * result[3])) / new_total) if new_total > 0 else 0.0
            
            cursor.execute('''
                UPDATE time_series_data 
                SET fraud_count = ?, total_analyses = ?, avg_risk_score = ?
                WHERE id = ?
            ''', (new_fraud_count, new_total, new_avg_risk, time_id))
        else:
            # Insert new time slot
            fraud_count = 1 if analysis_data.get('fraud_probability', 0) > 0.5 else 0
            cursor.execute('''
                INSERT INTO time_series_data 
                (date, hour, fraud_count, avg_risk_score, total_analyses)
                VALUES (?, ?, ?, ?, 1)
            ''', (date, hour, fraud_count, analysis_data.get('risk_score', 0.0)))
        
        conn.commit()
        conn.close()
    
    def get_analysis_history(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get recent analysis history"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM analysis_results 
            ORDER BY timestamp DESC 
            LIMIT ?
        ''', (limit,))
        
        columns = [description[0] for description in cursor.description]
        results = []
        for row in cursor.fetchall():
            result_dict = dict(zip(columns, row))
            result_dict['input_data'] = json.loads(result_dict['input_data'])
            result_dict['results'] = json.loads(result_dict['results'])
            results.append(result_dict)
        
        conn.close()
        return results
    
    def get_fraud_entities(self) -> List[Dict[str, Any]]:
        """Get all fraud entities for network analysis"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM fraud_entities 
            ORDER BY analysis_count DESC, last_seen DESC
        ''')
        
        columns = [description[0] for description in cursor.description]
        results = []
        for row in cursor.fetchall():
            result_dict = dict(zip(columns, row))
            result_dict['metadata'] = json.loads(result_dict['metadata'])
            results.append(result_dict)
        
        conn.close()
        return results
    
    def get_geographic_data(self) -> List[Dict[str, Any]]:
        """Get geographic fraud data"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM geographic_data 
            ORDER BY fraud_count DESC, risk_score DESC
        ''')
        
        columns = [description[0] for description in cursor.description]
        results = []
        for row in cursor.fetchall():
            results.append(dict(zip(columns, row)))
        
        conn.close()
        return results
    
    def get_time_series_data(self, days: int = 30) -> List[Dict[str, Any]]:
        """Get time series fraud data"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        start_date = (datetime.now() - timedelta(days=days)).date()
        cursor.execute('''
            SELECT * FROM time_series_data 
            WHERE date >= ? 
            ORDER BY date, hour
        ''', (start_date,))
        
        columns = [description[0] for description in cursor.description]
        results = []
        for row in cursor.fetchall():
            results.append(dict(zip(columns, row)))
        
        conn.close()
        return results
    
    def get_analytics_summary(self) -> Dict[str, Any]:
        """Get comprehensive analytics summary"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Total analyses
        cursor.execute('SELECT COUNT(*) FROM analysis_results')
        total_analyses = cursor.fetchone()[0]
        
        # High-risk analyses
        cursor.execute('SELECT COUNT(*) FROM analysis_results WHERE risk_score > 0.7')
        high_risk_analyses = cursor.fetchone()[0]
        
        # Total entities
        cursor.execute('SELECT COUNT(*) FROM fraud_entities')
        total_entities = cursor.fetchone()[0]
        
        # Total locations
        cursor.execute('SELECT COUNT(*) FROM geographic_data')
        total_locations = cursor.fetchone()[0]
        
        # Recent fraud count (last 24 hours)
        yesterday = datetime.now() - timedelta(days=1)
        cursor.execute('SELECT COUNT(*) FROM analysis_results WHERE timestamp > ?', (yesterday,))
        recent_analyses = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'total_analyses': total_analyses,
            'high_risk_analyses': high_risk_analyses,
            'total_entities': total_entities,
            'total_locations': total_locations,
            'recent_analyses': recent_analyses,
            'risk_percentage': (high_risk_analyses / total_analyses * 100) if total_analyses > 0 else 0
        }
