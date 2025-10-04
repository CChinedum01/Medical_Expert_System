"""
Patient Facts Management for Arthritis Expert System
"""

class PatientFacts:
    """
    Manages patient data and converts it into facts for the inference engine
    """
    
    def __init__(self, patient_data):
        self.patient_data = patient_data
        self.derived_facts = self._derive_additional_facts()
    
    def _derive_additional_facts(self):
        """
        Derive additional facts from basic patient data
        """
        derived = {}
        
        # BMI calculation
        weight = self.patient_data.get('weight', 0)
        height = self.patient_data.get('height', 0)
        if weight > 0 and height > 0:
            bmi = weight / ((height / 100) ** 2)
            derived['bmi'] = bmi
            derived['obesity'] = bmi >= 30
            derived['overweight'] = bmi >= 25
        
        # Age groups
        age = self.patient_data.get('age', 0)
        derived['elderly'] = age >= 65
        derived['middle_aged'] = 40 <= age < 65
        derived['young_adult'] = 18 <= age < 40
        derived['adolescent'] = 12 <= age < 18
        
        # Risk factors
        derived['high_risk_occupation'] = self.patient_data.get('occupation') in [
            'Physical Labor', 'Sports/Athletic'
        ]
        
        # Symptom severity assessment
        pain_intensity = self.patient_data.get('pain_intensity', 0)
        derived['severe_pain'] = pain_intensity >= 7
        derived['moderate_pain'] = 4 <= pain_intensity < 7
        derived['mild_pain'] = 1 <= pain_intensity < 4
        
        # Duration categories
        duration = self.patient_data.get('symptom_duration', '')
        derived['acute_symptoms'] = duration in ['Less than 1 month', '1-3 months']
        derived['chronic_symptoms'] = duration in ['1-2 years', 'More than 2 years']
        
        # Joint involvement patterns
        joint_locations = self.patient_data.get('joint_pain_locations', [])
        derived['small_joint_involvement'] = any(joint in joint_locations for joint in [
            'Fingers (PIP)', 'Fingers (DIP)', 'Fingers (MCP)', 'Toes'
        ])
        derived['large_joint_involvement'] = any(joint in joint_locations for joint in [
            'Knees', 'Hips', 'Shoulders', 'Elbows'
        ])
        derived['axial_involvement'] = any(joint in joint_locations for joint in [
            'Spine (Cervical)', 'Spine (Lumbar)', 'Sacroiliac joints'
        ])
        
        # Inflammatory indicators
        morning_stiffness = self.patient_data.get('morning_stiffness', 'None')
        derived['inflammatory_pattern'] = morning_stiffness in ['1-2 hours', 'More than 2 hours']
        derived['mechanical_pattern'] = morning_stiffness in ['None', 'Less than 30 minutes']
        
        # Systemic involvement
        constitutional_symptoms = self.patient_data.get('constitutional_symptoms', [])
        derived['systemic_symptoms_present'] = len([s for s in constitutional_symptoms if s != 'None']) >= 2
        
        # Swelling pattern
        joint_swelling = self.patient_data.get('joint_swelling', [])
        derived['active_synovitis'] = len([s for s in joint_swelling if s != 'None']) >= 1
        
        return derived
    
    def get_all_facts(self):
        """
        Get all facts (original + derived) for inference engine
        """
        all_facts = self.patient_data.copy()
        all_facts.update(self.derived_facts)
        return all_facts
    
    def get_fact(self, fact_name):
        """
        Get a specific fact value
        """
        return self.get_all_facts().get(fact_name)
    
    def has_symptom(self, symptom, category):
        """
        Check if patient has a specific symptom in a category
        """
        symptoms = self.patient_data.get(category, [])
        return symptom in symptoms
    
    def get_joint_involvement_count(self):
        """
        Get total number of joints involved
        """
        return len(self.patient_data.get('joint_pain_locations', []))
    
    def get_symptom_severity_score(self):
        """
        Calculate overall symptom severity score
        """
        score = 0
        
        # Pain intensity component (0-4 points)
        pain = self.patient_data.get('pain_intensity', 0)
        score += min(pain / 2.5, 4)
        
        # Morning stiffness component (0-3 points)
        stiffness = self.patient_data.get('morning_stiffness', 'None')
        stiffness_scores = {
            'None': 0,
            'Less than 30 minutes': 0.5,
            '30-60 minutes': 1,
            '1-2 hours': 2,
            'More than 2 hours': 3
        }
        score += stiffness_scores.get(stiffness, 0)
        
        # Functional limitation component (0-3 points)
        rom = self.patient_data.get('range_of_motion', 'Normal')
        rom_scores = {
            'Normal': 0,
            'Mildly limited': 1,
            'Moderately limited': 2,
            'Severely limited': 3
        }
        score += rom_scores.get(rom, 0)
        
        # Systemic symptoms component (0-2 points)
        constitutional = self.patient_data.get('constitutional_symptoms', [])
        systemic_count = len([s for s in constitutional if s != 'None'])
        score += min(systemic_count / 2, 2)
        
        return min(score, 12)  # Cap at 12 points
    
    def get_inflammatory_markers(self):
        """
        Get indicators of inflammatory vs mechanical arthritis
        """
        inflammatory_score = 0
        mechanical_score = 0
        
        # Morning stiffness
        stiffness = self.patient_data.get('morning_stiffness', 'None')
        if stiffness in ['1-2 hours', 'More than 2 hours']:
            inflammatory_score += 3
        elif stiffness in ['None', 'Less than 30 minutes']:
            mechanical_score += 2
        
        # Pain timing
        pain_timing = self.patient_data.get('pain_timing', [])
        if 'After activity' in pain_timing:
            mechanical_score += 2
        if 'After rest' in pain_timing:
            inflammatory_score += 2
        if 'Morning' in pain_timing:
            inflammatory_score += 1
        
        # Joint signs
        if self.derived_facts.get('active_synovitis', False):
            inflammatory_score += 2
        
        # Systemic symptoms
        if self.derived_facts.get('systemic_symptoms_present', False):
            inflammatory_score += 2
        
        return {
            'inflammatory_score': inflammatory_score,
            'mechanical_score': mechanical_score,
            'predominant_pattern': 'inflammatory' if inflammatory_score > mechanical_score else 'mechanical'
        }
    
    def get_differential_diagnosis_hints(self):
        """
        Get specific hints for differential diagnosis
        """
        hints = []
        
        # Age-related hints
        age = self.patient_data.get('age', 0)
        if age < 18:
            hints.append('Consider juvenile arthritis forms')
        elif age > 50:
            hints.append('Osteoarthritis more likely')
        
        # Gender-related hints
        gender = self.patient_data.get('gender', '')
        if gender == 'Male' and 30 <= age <= 50:
            hints.append('Consider gout and ankylosing spondylitis')
        elif gender == 'Female' and 20 <= age <= 60:
            hints.append('Consider rheumatoid arthritis')
        
        # Joint pattern hints
        joint_locations = self.patient_data.get('joint_pain_locations', [])
        if 'Big toe' in str(joint_locations) or 'Toes' in joint_locations:
            hints.append('Consider gout, especially if monoarticular')
        
        if self.derived_facts.get('small_joint_involvement') and self.patient_data.get('pain_pattern') == 'Symmetrical':
            hints.append('Consider rheumatoid arthritis')
        
        if self.derived_facts.get('axial_involvement'):
            hints.append('Consider ankylosing spondylitis or axial spondyloarthritis')
        
        # Skin involvement
        skin_symptoms = self.patient_data.get('skin_symptoms', [])
        if any(symptom in skin_symptoms for symptom in ['Psoriatic plaques', 'Nail pitting']):
            hints.append('Consider psoriatic arthritis')
        
        return hints
    
    def validate_data_completeness(self):
        """
        Validate completeness of patient data
        """
        required_fields = [
            'age', 'gender', 'joint_pain_locations', 'pain_intensity', 
            'morning_stiffness', 'symptom_duration'
        ]
        
        missing_fields = []
        incomplete_fields = []
        
        for field in required_fields:
            if field not in self.patient_data:
                missing_fields.append(field)
            elif not self.patient_data[field]:
                incomplete_fields.append(field)
        
        return {
            'is_complete': len(missing_fields) == 0 and len(incomplete_fields) == 0,
            'missing_fields': missing_fields,
            'incomplete_fields': incomplete_fields,
            'completeness_score': 1.0 - (len(missing_fields) + len(incomplete_fields)) / len(required_fields)
        }
