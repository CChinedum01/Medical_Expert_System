"""
Database Manager for Arthritis Expert System
Handles patient records and diagnosis history storage
"""

import psycopg2
import os
import json
from datetime import datetime
from typing import Dict, List, Optional

class DatabaseManager:
    """
    Manages database connections and operations for patient history
    """
    
    def __init__(self):
        self.connection = None
        self.connect()
        self.initialize_schema()
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = psycopg2.connect(
                os.environ.get('DATABASE_URL')
            )
            self.connection.autocommit = False
        except Exception as e:
            print(f"Database connection error: {e}")
            raise
    
    def initialize_schema(self):
        """Create database tables if they don't exist"""
        cursor = self.connection.cursor()
        
        try:
            # Patients table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS patients (
                    patient_id SERIAL PRIMARY KEY,
                    name VARCHAR(255),
                    age INTEGER,
                    gender VARCHAR(50),
                    weight DECIMAL(5,2),
                    height DECIMAL(5,2),
                    occupation VARCHAR(100),
                    activity_level VARCHAR(50),
                    smoking VARCHAR(50),
                    alcohol VARCHAR(50),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Diagnosis sessions table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS diagnosis_sessions (
                    session_id SERIAL PRIMARY KEY,
                    patient_id INTEGER REFERENCES patients(patient_id),
                    session_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    primary_diagnosis VARCHAR(255),
                    primary_confidence DECIMAL(5,2),
                    severity_assessment VARCHAR(50),
                    total_rules_fired INTEGER,
                    patient_data JSONB,
                    diagnosis_results JSONB,
                    notes TEXT
                )
            """)
            
            # Medical history table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS medical_history (
                    history_id SERIAL PRIMARY KEY,
                    patient_id INTEGER REFERENCES patients(patient_id),
                    family_history JSONB,
                    previous_injuries JSONB,
                    medications JSONB,
                    comorbidities JSONB,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(patient_id)
                )
            """)
            
            # Symptoms table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS symptoms (
                    symptom_id SERIAL PRIMARY KEY,
                    session_id INTEGER REFERENCES diagnosis_sessions(session_id),
                    joint_pain_locations JSONB,
                    pain_pattern VARCHAR(100),
                    pain_intensity INTEGER,
                    pain_timing JSONB,
                    morning_stiffness VARCHAR(100),
                    symptom_duration VARCHAR(100),
                    constitutional_symptoms JSONB,
                    other_symptoms JSONB
                )
            """)
            
            # Fired rules table (for analysis)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS fired_rules_log (
                    log_id SERIAL PRIMARY KEY,
                    session_id INTEGER REFERENCES diagnosis_sessions(session_id),
                    rule_id VARCHAR(50),
                    rule_name VARCHAR(255),
                    conclusion VARCHAR(100),
                    weight DECIMAL(3,2),
                    fired_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            self.connection.commit()
            print("Database schema initialized successfully")
            
        except Exception as e:
            self.connection.rollback()
            print(f"Error initializing schema: {e}")
            raise
        finally:
            cursor.close()
    
    def save_patient(self, patient_data: Dict) -> int:
        """
        Save patient information and return patient_id
        
        Args:
            patient_data (dict): Patient demographic information
            
        Returns:
            int: patient_id
        """
        cursor = self.connection.cursor()
        
        try:
            cursor.execute("""
                INSERT INTO patients (name, age, gender, weight, height, occupation, 
                                    activity_level, smoking, alcohol)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING patient_id
            """, (
                patient_data.get('name', 'Anonymous'),
                patient_data.get('age'),
                patient_data.get('gender'),
                patient_data.get('weight'),
                patient_data.get('height'),
                patient_data.get('occupation'),
                patient_data.get('activity_level'),
                patient_data.get('smoking'),
                patient_data.get('alcohol')
            ))
            
            patient_id = cursor.fetchone()[0]
            self.connection.commit()
            
            # Save medical history
            self._save_medical_history(patient_id, patient_data, cursor)
            
            return patient_id
            
        except Exception as e:
            self.connection.rollback()
            print(f"Error saving patient: {e}")
            raise
        finally:
            cursor.close()
    
    def _save_medical_history(self, patient_id: int, patient_data: Dict, cursor):
        """Save patient medical history"""
        try:
            cursor.execute("""
                INSERT INTO medical_history (patient_id, family_history, previous_injuries, 
                                            medications, comorbidities)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (patient_id) DO UPDATE SET
                    family_history = EXCLUDED.family_history,
                    previous_injuries = EXCLUDED.previous_injuries,
                    medications = EXCLUDED.medications,
                    comorbidities = EXCLUDED.comorbidities
            """, (
                patient_id,
                json.dumps(patient_data.get('family_history', [])),
                json.dumps(patient_data.get('previous_injuries', [])),
                json.dumps(patient_data.get('medications', [])),
                json.dumps(patient_data.get('comorbidities', []))
            ))
            self.connection.commit()
        except Exception as e:
            self.connection.rollback()
            print(f"Error saving medical history: {e}")
    
    def get_patient(self, patient_id: int) -> Optional[Dict]:
        """
        Get complete patient information including medical history
        
        Args:
            patient_id (int): Patient identifier
            
        Returns:
            dict: Complete patient data
        """
        cursor = self.connection.cursor()
        
        try:
            # Get patient demographics
            cursor.execute("""
                SELECT name, age, gender, weight, height, occupation, 
                       activity_level, smoking, alcohol
                FROM patients
                WHERE patient_id = %s
            """, (patient_id,))
            
            row = cursor.fetchone()
            if not row:
                return None
            
            patient_data = {
                'patient_id': patient_id,
                'name': row[0],
                'age': row[1],
                'gender': row[2],
                'weight': float(row[3]) if row[3] else 0,
                'height': float(row[4]) if row[4] else 0,
                'occupation': row[5],
                'activity_level': row[6],
                'smoking': row[7],
                'alcohol': row[8]
            }
            
            # Get medical history
            cursor.execute("""
                SELECT family_history, previous_injuries, medications, comorbidities
                FROM medical_history
                WHERE patient_id = %s
            """, (patient_id,))
            
            history_row = cursor.fetchone()
            if history_row:
                patient_data.update({
                    'family_history': history_row[0] if history_row[0] else [],
                    'previous_injuries': history_row[1] if history_row[1] else [],
                    'medications': history_row[2] if history_row[2] else [],
                    'comorbidities': history_row[3] if history_row[3] else []
                })
            else:
                patient_data.update({
                    'family_history': [],
                    'previous_injuries': [],
                    'medications': [],
                    'comorbidities': []
                })
            
            return patient_data
            
        finally:
            cursor.close()
    
    def save_diagnosis_session(self, patient_id: int, patient_data: Dict, 
                              diagnosis_results: Dict) -> int:
        """
        Save diagnosis session
        
        Args:
            patient_id (int): Patient identifier
            patient_data (dict): Complete patient data
            diagnosis_results (dict): Diagnosis results from expert system
            
        Returns:
            int: session_id
        """
        cursor = self.connection.cursor()
        
        try:
            cursor.execute("""
                INSERT INTO diagnosis_sessions 
                (patient_id, primary_diagnosis, primary_confidence, severity_assessment,
                 total_rules_fired, patient_data, diagnosis_results)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING session_id
            """, (
                patient_id,
                diagnosis_results.get('primary_diagnosis'),
                diagnosis_results.get('primary_confidence'),
                diagnosis_results.get('severity_assessment'),
                diagnosis_results.get('total_rules_fired'),
                json.dumps(patient_data),
                json.dumps(diagnosis_results, default=str)
            ))
            
            session_id = cursor.fetchone()[0]
            
            # Save symptoms
            self._save_symptoms(session_id, patient_data, cursor)
            
            # Save fired rules log
            self._save_fired_rules(session_id, diagnosis_results.get('fired_rules', []), cursor)
            
            self.connection.commit()
            return session_id
            
        except Exception as e:
            self.connection.rollback()
            print(f"Error saving diagnosis session: {e}")
            raise
        finally:
            cursor.close()
    
    def _save_symptoms(self, session_id: int, patient_data: Dict, cursor):
        """Save symptom data"""
        try:
            cursor.execute("""
                INSERT INTO symptoms 
                (session_id, joint_pain_locations, pain_pattern, pain_intensity,
                 pain_timing, morning_stiffness, symptom_duration, 
                 constitutional_symptoms, other_symptoms)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                session_id,
                json.dumps(patient_data.get('joint_pain_locations', [])),
                patient_data.get('pain_pattern'),
                patient_data.get('pain_intensity'),
                json.dumps(patient_data.get('pain_timing', [])),
                patient_data.get('morning_stiffness'),
                patient_data.get('symptom_duration'),
                json.dumps(patient_data.get('constitutional_symptoms', [])),
                json.dumps(patient_data.get('other_symptoms', []))
            ))
        except Exception as e:
            print(f"Error saving symptoms: {e}")
    
    def _save_fired_rules(self, session_id: int, fired_rules: List[Dict], cursor):
        """Save fired rules for analysis"""
        try:
            for rule in fired_rules:
                cursor.execute("""
                    INSERT INTO fired_rules_log 
                    (session_id, rule_id, rule_name, conclusion, weight)
                    VALUES (%s, %s, %s, %s, %s)
                """, (
                    session_id,
                    rule.get('id'),
                    rule.get('rule_name'),
                    rule.get('conclusion'),
                    rule.get('weight')
                ))
        except Exception as e:
            print(f"Error saving fired rules: {e}")
    
    def get_patient_history(self, patient_id: int) -> List[Dict]:
        """
        Get all diagnosis sessions for a patient
        
        Args:
            patient_id (int): Patient identifier
            
        Returns:
            list: List of diagnosis sessions
        """
        cursor = self.connection.cursor()
        
        try:
            cursor.execute("""
                SELECT session_id, session_date, primary_diagnosis, 
                       primary_confidence, severity_assessment, total_rules_fired
                FROM diagnosis_sessions
                WHERE patient_id = %s
                ORDER BY session_date DESC
            """, (patient_id,))
            
            sessions = []
            for row in cursor.fetchall():
                sessions.append({
                    'session_id': row[0],
                    'session_date': row[1],
                    'primary_diagnosis': row[2],
                    'primary_confidence': float(row[3]) if row[3] else 0,
                    'severity_assessment': row[4],
                    'total_rules_fired': row[5]
                })
            
            return sessions
            
        finally:
            cursor.close()
    
    def get_session_details(self, session_id: int) -> Optional[Dict]:
        """
        Get detailed information about a specific diagnosis session
        
        Args:
            session_id (int): Session identifier
            
        Returns:
            dict: Complete session data
        """
        cursor = self.connection.cursor()
        
        try:
            cursor.execute("""
                SELECT patient_data, diagnosis_results, session_date
                FROM diagnosis_sessions
                WHERE session_id = %s
            """, (session_id,))
            
            row = cursor.fetchone()
            if row:
                return {
                    'patient_data': row[0],
                    'diagnosis_results': row[1],
                    'session_date': row[2]
                }
            return None
            
        finally:
            cursor.close()
    
    def get_all_patients(self) -> List[Dict]:
        """Get all patients"""
        cursor = self.connection.cursor()
        
        try:
            cursor.execute("""
                SELECT patient_id, name, age, gender, created_at
                FROM patients
                ORDER BY created_at DESC
            """)
            
            patients = []
            for row in cursor.fetchall():
                patients.append({
                    'patient_id': row[0],
                    'name': row[1],
                    'age': row[2],
                    'gender': row[3],
                    'created_at': row[4]
                })
            
            return patients
            
        finally:
            cursor.close()
    
    def update_patient(self, patient_id: int, patient_data: Dict):
        """Update patient information"""
        cursor = self.connection.cursor()
        
        try:
            cursor.execute("""
                UPDATE patients
                SET name = %s, age = %s, gender = %s, weight = %s, height = %s,
                    occupation = %s, activity_level = %s, smoking = %s, 
                    alcohol = %s, updated_at = CURRENT_TIMESTAMP
                WHERE patient_id = %s
            """, (
                patient_data.get('name', 'Anonymous'),
                patient_data.get('age'),
                patient_data.get('gender'),
                patient_data.get('weight'),
                patient_data.get('height'),
                patient_data.get('occupation'),
                patient_data.get('activity_level'),
                patient_data.get('smoking'),
                patient_data.get('alcohol'),
                patient_id
            ))
            
            # Update medical history
            self._save_medical_history(patient_id, patient_data, cursor)
            
            self.connection.commit()
            
        except Exception as e:
            self.connection.rollback()
            print(f"Error updating patient: {e}")
            raise
        finally:
            cursor.close()
    
    def get_diagnosis_statistics(self) -> Dict:
        """Get overall diagnosis statistics"""
        cursor = self.connection.cursor()
        
        try:
            # Total sessions
            cursor.execute("SELECT COUNT(*) FROM diagnosis_sessions")
            total_sessions = cursor.fetchone()[0]
            
            # Most common diagnoses
            cursor.execute("""
                SELECT primary_diagnosis, COUNT(*) as count
                FROM diagnosis_sessions
                WHERE primary_diagnosis IS NOT NULL
                GROUP BY primary_diagnosis
                ORDER BY count DESC
                LIMIT 5
            """)
            common_diagnoses = [{'diagnosis': row[0], 'count': row[1]} 
                              for row in cursor.fetchall()]
            
            # Average confidence
            cursor.execute("""
                SELECT AVG(primary_confidence) 
                FROM diagnosis_sessions
                WHERE primary_confidence IS NOT NULL
            """)
            avg_confidence = cursor.fetchone()[0] or 0
            
            return {
                'total_sessions': total_sessions,
                'common_diagnoses': common_diagnoses,
                'average_confidence': float(avg_confidence)
            }
            
        finally:
            cursor.close()
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
