"""
Knowledge Base for Arthritis Diagnosis Expert System
Contains comprehensive medical rules and facts for arthritis diagnosis
"""

class ArthritisKnowledgeBase:
    """
    Comprehensive knowledge base containing 100+ rules for arthritis diagnosis
    """
    
    def __init__(self):
        self.rules = self._initialize_rules()
        self.facts = self._initialize_facts()
        
    def _initialize_rules(self):
        """Initialize comprehensive rule set for arthritis diagnosis"""
        rules = []
        
        # Rheumatoid Arthritis Rules (25 rules)
        rules.extend(self._get_rheumatoid_arthritis_rules())
        
        # Osteoarthritis Rules (25 rules)
        rules.extend(self._get_osteoarthritis_rules())
        
        # Gout Rules (20 rules)
        rules.extend(self._get_gout_rules())
        
        # Psoriatic Arthritis Rules (20 rules)
        rules.extend(self._get_psoriatic_arthritis_rules())
        
        # Ankylosing Spondylitis Rules (15 rules)
        rules.extend(self._get_ankylosing_spondylitis_rules())
        
        # General Arthritis Rules (15 rules)
        rules.extend(self._get_general_arthritis_rules())
        
        return rules
    
    def _get_rheumatoid_arthritis_rules(self):
        """Rules specific to Rheumatoid Arthritis diagnosis"""
        return [
            {
                'id': 'RA001',
                'name': 'RA Symmetrical Joint Pattern',
                'condition': lambda facts: (
                    facts.get('pain_pattern') == 'Symmetrical' and
                    len(set(facts.get('joint_pain_locations', [])) & 
                        {'Fingers (MCP)', 'Fingers (PIP)', 'Wrists'}) >= 2
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.8,
                'explanation': 'Symmetrical involvement of small joints (MCP, PIP, wrists) is highly suggestive of RA'
            },
            {
                'id': 'RA002',
                'name': 'RA Morning Stiffness',
                'condition': lambda facts: (
                    facts.get('morning_stiffness') in ['1-2 hours', 'More than 2 hours']
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.7,
                'explanation': 'Prolonged morning stiffness (>1 hour) is characteristic of inflammatory arthritis, especially RA'
            },
            {
                'id': 'RA003',
                'name': 'RA Rheumatoid Nodules',
                'condition': lambda facts: (
                    'Rheumatoid nodules' in facts.get('ra_symptoms', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.9,
                'explanation': 'Rheumatoid nodules are pathognomonic for RA when present'
            },
            {
                'id': 'RA004',
                'name': 'RA Young Adult Onset',
                'condition': lambda facts: (
                    facts.get('age', 0) >= 20 and facts.get('age', 0) <= 50 and
                    facts.get('gender') == 'Female'
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.6,
                'explanation': 'RA commonly affects women in their 20s-50s'
            },
            {
                'id': 'RA005',
                'name': 'RA Constitutional Symptoms',
                'condition': lambda facts: (
                    len(set(facts.get('constitutional_symptoms', [])) & 
                        {'Fatigue', 'Fever', 'Weight loss'}) >= 2
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.6,
                'explanation': 'Systemic symptoms like fatigue, fever, and weight loss suggest inflammatory arthritis'
            },
            {
                'id': 'RA006',
                'name': 'RA Family History',
                'condition': lambda facts: (
                    'Rheumatoid Arthritis' in facts.get('family_history', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.5,
                'explanation': 'Family history of RA increases risk due to genetic predisposition'
            },
            {
                'id': 'RA007',
                'name': 'RA Joint Swelling Pattern',
                'condition': lambda facts: (
                    len(set(facts.get('joint_swelling', [])) & 
                        {'Fingers', 'Wrists'}) >= 2
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.7,
                'explanation': 'Symmetrical swelling of small joints is typical in RA'
            },
            {
                'id': 'RA008',
                'name': 'RA Joint Deformity',
                'condition': lambda facts: (
                    len(set(facts.get('joint_deformity', [])) & 
                        {'Swan neck deformity', 'Boutonniere deformity', 'Ulnar deviation'}) >= 1
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.8,
                'explanation': 'Characteristic deformities indicate advanced RA'
            },
            {
                'id': 'RA009',
                'name': 'RA Eye Involvement',
                'condition': lambda facts: (
                    'Dry eyes' in facts.get('eye_symptoms', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.4,
                'explanation': 'Sicca syndrome (dry eyes) can be associated with RA'
            },
            {
                'id': 'RA010',
                'name': 'RA Duration Factor',
                'condition': lambda facts: (
                    facts.get('symptom_duration') in ['3-6 months', '6 months - 1 year', 
                                                     '1-2 years', 'More than 2 years']
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.5,
                'explanation': 'RA typically has persistent symptoms lasting months to years'
            },
            {
                'id': 'RA011',
                'name': 'RA Multiple Joint Involvement',
                'condition': lambda facts: (
                    len(facts.get('joint_pain_locations', [])) >= 5
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.6,
                'explanation': 'Polyarticular involvement (≥5 joints) suggests RA'
            },
            {
                'id': 'RA012',
                'name': 'RA Weather Sensitivity',
                'condition': lambda facts: (
                    'Weather changes' in facts.get('pain_timing', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.3,
                'explanation': 'Weather sensitivity is common in inflammatory arthritis'
            },
            {
                'id': 'RA013',
                'name': 'RA Muscle Weakness',
                'condition': lambda facts: (
                    'Muscle weakness' in facts.get('other_symptoms', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.4,
                'explanation': 'Muscle weakness can accompany RA due to inflammation'
            },
            {
                'id': 'RA014',
                'name': 'RA Sleep Disturbance',
                'condition': lambda facts: (
                    'Sleep disturbance' in facts.get('constitutional_symptoms', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.4,
                'explanation': 'Sleep disruption is common due to pain and inflammation'
            },
            {
                'id': 'RA015',
                'name': 'RA Joint Warmth',
                'condition': lambda facts: (
                    len(facts.get('joint_warmth', [])) >= 2 and 'None' not in facts.get('joint_warmth', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.6,
                'explanation': 'Joint warmth indicates active inflammation typical of RA'
            },
            # Additional RA rules (RA016-RA025)
            {
                'id': 'RA016',
                'name': 'RA Raynauds Phenomenon',
                'condition': lambda facts: (
                    "Raynaud's phenomenon" in facts.get('other_symptoms', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.3,
                'explanation': "Raynaud's phenomenon can be associated with RA"
            },
            {
                'id': 'RA017',
                'name': 'RA Smoking History',
                'condition': lambda facts: (
                    facts.get('smoking') in ['Former', 'Current']
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.3,
                'explanation': 'Smoking is a risk factor for RA development'
            },
            {
                'id': 'RA018',
                'name': 'RA Joint Redness',
                'condition': lambda facts: (
                    len(facts.get('joint_redness', [])) >= 2 and 'None' not in facts.get('joint_redness', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.6,
                'explanation': 'Joint redness indicates active inflammation'
            },
            {
                'id': 'RA019',
                'name': 'RA Prolonged Morning Symptoms',
                'condition': lambda facts: (
                    'Morning' in facts.get('pain_timing', []) and
                    facts.get('morning_stiffness') in ['1-2 hours', 'More than 2 hours']
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.8,
                'explanation': 'Morning pain with prolonged stiffness is characteristic of RA'
            },
            {
                'id': 'RA020',
                'name': 'RA Positive RF History',
                'condition': lambda facts: (
                    'Positive rheumatoid factor (if known)' in facts.get('ra_symptoms', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.9,
                'explanation': 'Positive rheumatoid factor is a key serological marker for RA'
            },
            {
                'id': 'RA021',
                'name': 'RA Hand Joint Pattern',
                'condition': lambda facts: (
                    len(set(facts.get('joint_pain_locations', [])) & 
                        {'Fingers (PIP)', 'Fingers (MCP)', 'Wrists'}) == 3
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.9,
                'explanation': 'Classic RA pattern involves PIP, MCP, and wrist joints'
            },
            {
                'id': 'RA022',
                'name': 'RA Foot Involvement',
                'condition': lambda facts: (
                    'Toes' in facts.get('joint_pain_locations', []) and
                    facts.get('pain_pattern') == 'Symmetrical'
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.6,
                'explanation': 'Symmetrical toe joint involvement suggests RA'
            },
            {
                'id': 'RA023',
                'name': 'RA Activity Relationship',
                'condition': lambda facts: (
                    'After rest' in facts.get('pain_timing', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.5,
                'explanation': 'Pain after rest (gel phenomenon) is common in inflammatory arthritis'
            },
            {
                'id': 'RA024',
                'name': 'RA Subcutaneous Nodules',
                'condition': lambda facts: (
                    'Subcutaneous nodules' in facts.get('skin_symptoms', [])
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.8,
                'explanation': 'Subcutaneous nodules are characteristic of RA'
            },
            {
                'id': 'RA025',
                'name': 'RA High Pain Intensity',
                'condition': lambda facts: (
                    facts.get('pain_intensity', 0) >= 7 and
                    facts.get('morning_stiffness') in ['1-2 hours', 'More than 2 hours']
                ),
                'conclusion': 'rheumatoid_arthritis',
                'weight': 0.7,
                'explanation': 'High pain intensity with prolonged morning stiffness suggests active RA'
            }
        ]
    
    def _get_osteoarthritis_rules(self):
        """Rules specific to Osteoarthritis diagnosis"""
        return [
            {
                'id': 'OA001',
                'name': 'OA Age Factor',
                'condition': lambda facts: facts.get('age', 0) >= 50,
                'conclusion': 'osteoarthritis',
                'weight': 0.7,
                'explanation': 'OA prevalence increases significantly after age 50'
            },
            {
                'id': 'OA002',
                'name': 'OA Large Joint Pattern',
                'condition': lambda facts: (
                    len(set(facts.get('joint_pain_locations', [])) & 
                        {'Knees', 'Hips'}) >= 1
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.8,
                'explanation': 'OA commonly affects weight-bearing joints like knees and hips'
            },
            {
                'id': 'OA003',
                'name': 'OA DIP Joint Involvement',
                'condition': lambda facts: (
                    'Fingers (DIP)' in facts.get('joint_pain_locations', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.8,
                'explanation': 'DIP joint involvement is characteristic of hand OA'
            },
            {
                'id': 'OA004',
                'name': 'OA Activity-Related Pain',
                'condition': lambda facts: (
                    'Pain worse with activity' in facts.get('oa_symptoms', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.9,
                'explanation': 'Activity-related pain that improves with rest is classic for OA'
            },
            {
                'id': 'OA005',
                'name': 'OA Rest Relief',
                'condition': lambda facts: (
                    'Relief with rest' in facts.get('oa_symptoms', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.8,
                'explanation': 'Pain relief with rest distinguishes OA from inflammatory arthritis'
            },
            {
                'id': 'OA006',
                'name': 'OA Joint Crepitus',
                'condition': lambda facts: (
                    'Joint crepitus' in facts.get('oa_symptoms', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.8,
                'explanation': 'Crepitus indicates cartilage damage typical of OA'
            },
            {
                'id': 'OA007',
                'name': 'OA Bone Spurs',
                'condition': lambda facts: (
                    'Bone spurs' in facts.get('oa_symptoms', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.9,
                'explanation': 'Osteophytes (bone spurs) are pathognomonic for OA'
            },
            {
                'id': 'OA008',
                'name': 'OA Joint Enlargement',
                'condition': lambda facts: (
                    'Joint enlargement' in facts.get('oa_symptoms', []) or
                    'Joint enlargement' in facts.get('joint_deformity', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.7,
                'explanation': 'Joint enlargement due to osteophytes and synovial thickening'
            },
            {
                'id': 'OA009',
                'name': 'OA Minimal Morning Stiffness',
                'condition': lambda facts: (
                    facts.get('morning_stiffness') in ['None', 'Less than 30 minutes']
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.6,
                'explanation': 'Brief or absent morning stiffness distinguishes OA from inflammatory arthritis'
            },
            {
                'id': 'OA010',
                'name': 'OA Weight Factor',
                'condition': lambda facts: (
                    facts.get('weight', 0) > 80 and
                    'Knees' in facts.get('joint_pain_locations', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.6,
                'explanation': 'Obesity is a risk factor for knee OA'
            },
            {
                'id': 'OA011',
                'name': 'OA Physical Labor History',
                'condition': lambda facts: (
                    facts.get('occupation') == 'Physical Labor'
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.5,
                'explanation': 'Repetitive joint use increases OA risk'
            },
            {
                'id': 'OA012',
                'name': 'OA Previous Injury',
                'condition': lambda facts: (
                    len(facts.get('previous_injuries', [])) >= 1 and
                    'None' not in facts.get('previous_injuries', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.6,
                'explanation': 'Previous joint injuries predispose to secondary OA'
            },
            {
                'id': 'OA013',
                'name': 'OA Asymmetrical Pattern',
                'condition': lambda facts: (
                    facts.get('pain_pattern') == 'Asymmetrical'
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.6,
                'explanation': 'OA often has asymmetrical joint involvement'
            },
            {
                'id': 'OA014',
                'name': 'OA Spine Involvement',
                'condition': lambda facts: (
                    len(set(facts.get('joint_pain_locations', [])) & 
                        {'Spine (Cervical)', 'Spine (Lumbar)'}) >= 1
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.7,
                'explanation': 'Spinal OA commonly affects cervical and lumbar regions'
            },
            {
                'id': 'OA015',
                'name': 'OA Family History',
                'condition': lambda facts: (
                    'Osteoarthritis' in facts.get('family_history', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.4,
                'explanation': 'Genetic predisposition contributes to OA risk'
            },
            # Additional OA rules (OA016-OA025)
            {
                'id': 'OA016',
                'name': 'OA Gender Factor',
                'condition': lambda facts: (
                    facts.get('gender') == 'Female' and facts.get('age', 0) >= 45
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.5,
                'explanation': 'Post-menopausal women have higher OA risk'
            },
            {
                'id': 'OA017',
                'name': 'OA Evening Pain',
                'condition': lambda facts: (
                    'Evening' in facts.get('pain_timing', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.6,
                'explanation': 'End-of-day pain is common in OA after daily activities'
            },
            {
                'id': 'OA018',
                'name': 'OA No Systemic Symptoms',
                'condition': lambda facts: (
                    facts.get('constitutional_symptoms') == ['None'] or
                    len(facts.get('constitutional_symptoms', [])) == 0
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.6,
                'explanation': 'OA typically lacks systemic symptoms'
            },
            {
                'id': 'OA019',
                'name': 'OA Progressive Course',
                'condition': lambda facts: (
                    facts.get('symptom_duration') in ['1-2 years', 'More than 2 years']
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.5,
                'explanation': 'OA typically has insidious, progressive onset'
            },
            {
                'id': 'OA020',
                'name': 'OA Limited ROM',
                'condition': lambda facts: (
                    facts.get('range_of_motion') in ['Moderately limited', 'Severely limited']
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.7,
                'explanation': 'Progressive loss of range of motion is characteristic of OA'
            },
            {
                'id': 'OA021',
                'name': 'OA Thumb Base',
                'condition': lambda facts: (
                    'Fingers (MCP)' in facts.get('joint_pain_locations', []) and
                    facts.get('age', 0) >= 50
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.7,
                'explanation': 'Thumb base OA (CMC joint) is common in older adults'
            },
            {
                'id': 'OA022',
                'name': 'OA No Joint Warmth',
                'condition': lambda facts: (
                    facts.get('joint_warmth') == ['None'] or
                    len(facts.get('joint_warmth', [])) == 0
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.5,
                'explanation': 'Minimal inflammation means less joint warmth in OA'
            },
            {
                'id': 'OA023',
                'name': 'OA Athletic History',
                'condition': lambda facts: (
                    facts.get('occupation') == 'Sports/Athletic' or
                    facts.get('activity_level') == 'Very High'
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.5,
                'explanation': 'High-impact sports can lead to premature OA'
            },
            {
                'id': 'OA024',
                'name': 'OA Mild Pain Intensity',
                'condition': lambda facts: (
                    facts.get('pain_intensity', 0) <= 5
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.4,
                'explanation': 'OA pain is often mild to moderate'
            },
            {
                'id': 'OA025',
                'name': 'OA Weather Independence',
                'condition': lambda facts: (
                    'Weather changes' not in facts.get('pain_timing', [])
                ),
                'conclusion': 'osteoarthritis',
                'weight': 0.3,
                'explanation': 'OA pain is less weather-dependent than inflammatory arthritis'
            }
        ]
    
    def _get_gout_rules(self):
        """Rules specific to Gout diagnosis"""
        return [
            {
                'id': 'GOUT001',
                'name': 'Gout Big Toe Classic',
                'condition': lambda facts: (
                    'Big toe involvement' in facts.get('gout_symptoms', [])
                ),
                'conclusion': 'gout',
                'weight': 0.9,
                'explanation': 'First metatarsophalangeal joint involvement is pathognomonic for gout'
            },
            {
                'id': 'GOUT002',
                'name': 'Gout Sudden Onset',
                'condition': lambda facts: (
                    'Sudden severe pain attacks' in facts.get('gout_symptoms', [])
                ),
                'conclusion': 'gout',
                'weight': 0.9,
                'explanation': 'Acute, sudden onset of severe pain is characteristic of gout attacks'
            },
            {
                'id': 'GOUT003',
                'name': 'Gout Male Predominance',
                'condition': lambda facts: (
                    facts.get('gender') == 'Male' and facts.get('age', 0) >= 30
                ),
                'conclusion': 'gout',
                'weight': 0.6,
                'explanation': 'Gout predominantly affects middle-aged men'
            },
            {
                'id': 'GOUT004',
                'name': 'Gout Tophi Deposits',
                'condition': lambda facts: (
                    'Crystal deposits (tophi)' in facts.get('gout_symptoms', []) or
                    'Tophi' in facts.get('skin_symptoms', [])
                ),
                'conclusion': 'gout',
                'weight': 0.9,
                'explanation': 'Tophi are pathognomonic for chronic gout'
            },
            {
                'id': 'GOUT005',
                'name': 'Gout High Uric Acid',
                'condition': lambda facts: (
                    'High uric acid (if known)' in facts.get('gout_symptoms', [])
                ),
                'conclusion': 'gout',
                'weight': 0.8,
                'explanation': 'Hyperuricemia is the underlying cause of gout'
            },
            {
                'id': 'GOUT006',
                'name': 'Gout Kidney Stone History',
                'condition': lambda facts: (
                    'Kidney stones history' in facts.get('gout_symptoms', [])
                ),
                'conclusion': 'gout',
                'weight': 0.7,
                'explanation': 'Uric acid kidney stones are associated with gout'
            },
            {
                'id': 'GOUT007',
                'name': 'Gout Monoarticular',
                'condition': lambda facts: (
                    len(facts.get('joint_pain_locations', [])) == 1
                ),
                'conclusion': 'gout',
                'weight': 0.7,
                'explanation': 'Acute gout typically presents as monoarthritis'
            },
            {
                'id': 'GOUT008',
                'name': 'Gout Alcohol Factor',
                'condition': lambda facts: (
                    facts.get('alcohol') in ['Moderate', 'Heavy']
                ),
                'conclusion': 'gout',
                'weight': 0.6,
                'explanation': 'Alcohol consumption increases uric acid levels and gout risk'
            },
            {
                'id': 'GOUT009',
                'name': 'Gout Night Pain',
                'condition': lambda facts: (
                    'Night' in facts.get('pain_timing', [])
                ),
                'conclusion': 'gout',
                'weight': 0.6,
                'explanation': 'Gout attacks often occur at night or early morning'
            },
            {
                'id': 'GOUT010',
                'name': 'Gout High Pain Intensity',
                'condition': lambda facts: (
                    facts.get('pain_intensity', 0) >= 8
                ),
                'conclusion': 'gout',
                'weight': 0.7,
                'explanation': 'Gout causes excruciating pain during acute attacks'
            },
            {
                'id': 'GOUT011',
                'name': 'Gout Joint Redness',
                'condition': lambda facts: (
                    len(facts.get('joint_redness', [])) >= 1 and 
                    'None' not in facts.get('joint_redness', [])
                ),
                'conclusion': 'gout',
                'weight': 0.8,
                'explanation': 'Intense joint erythema is characteristic of acute gout'
            },
            {
                'id': 'GOUT012',
                'name': 'Gout Joint Warmth',
                'condition': lambda facts: (
                    len(facts.get('joint_warmth', [])) >= 1 and 
                    'None' not in facts.get('joint_warmth', [])
                ),
                'conclusion': 'gout',
                'weight': 0.7,
                'explanation': 'Joint warmth indicates acute inflammatory response in gout'
            },
            {
                'id': 'GOUT013',
                'name': 'Gout Diabetes Comorbidity',
                'condition': lambda facts: (
                    'Diabetes' in facts.get('comorbidities', [])
                ),
                'conclusion': 'gout',
                'weight': 0.5,
                'explanation': 'Diabetes is associated with increased gout risk'
            },
            {
                'id': 'GOUT014',
                'name': 'Gout Hypertension',
                'condition': lambda facts: (
                    'Hypertension' in facts.get('comorbidities', [])
                ),
                'conclusion': 'gout',
                'weight': 0.5,
                'explanation': 'Hypertension and medications can increase gout risk'
            },
            {
                'id': 'GOUT015',
                'name': 'Gout Kidney Disease',
                'condition': lambda facts: (
                    'Kidney Disease' in facts.get('comorbidities', [])
                ),
                'conclusion': 'gout',
                'weight': 0.6,
                'explanation': 'Kidney disease impairs uric acid excretion'
            },
            {
                'id': 'GOUT016',
                'name': 'Gout Episodic Pattern',
                'condition': lambda facts: (
                    facts.get('symptom_duration') in ['Less than 1 month', '1-3 months']
                ),
                'conclusion': 'gout',
                'weight': 0.6,
                'explanation': 'Early gout presents as episodic attacks'
            },
            {
                'id': 'GOUT017',
                'name': 'Gout Ankle Involvement',
                'condition': lambda facts: (
                    'Ankles' in facts.get('joint_pain_locations', [])
                ),
                'conclusion': 'gout',
                'weight': 0.6,
                'explanation': 'Ankle involvement is common in gout'
            },
            {
                'id': 'GOUT018',
                'name': 'Gout Family History',
                'condition': lambda facts: (
                    'Gout' in facts.get('family_history', [])
                ),
                'conclusion': 'gout',
                'weight': 0.5,
                'explanation': 'Genetic factors contribute to gout susceptibility'
            },
            {
                'id': 'GOUT019',
                'name': 'Gout Response to Colchicine',
                'condition': lambda facts: (
                    'Uric Acid Reducers' in facts.get('medications', [])
                ),
                'conclusion': 'gout',
                'weight': 0.7,
                'explanation': 'Response to uric acid-lowering therapy supports gout diagnosis'
            },
            {
                'id': 'GOUT020',
                'name': 'Gout Joint Swelling',
                'condition': lambda facts: (
                    len(facts.get('joint_swelling', [])) >= 1 and
                    'None' not in facts.get('joint_swelling', []) and
                    facts.get('pain_intensity', 0) >= 7
                ),
                'conclusion': 'gout',
                'weight': 0.7,
                'explanation': 'Severe pain with joint swelling suggests acute gout'
            }
        ]
    
    def _get_psoriatic_arthritis_rules(self):
        """Rules specific to Psoriatic Arthritis diagnosis"""
        return [
            {
                'id': 'PSA001',
                'name': 'PSA Psoriasis Lesions',
                'condition': lambda facts: (
                    'Psoriasis skin lesions' in facts.get('psa_symptoms', []) or
                    'Psoriatic plaques' in facts.get('skin_symptoms', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.9,
                'explanation': 'Psoriasis skin lesions are present in 95% of PSA cases'
            },
            {
                'id': 'PSA002',
                'name': 'PSA Nail Changes',
                'condition': lambda facts: (
                    'Nail changes' in facts.get('psa_symptoms', []) or
                    'Nail pitting' in facts.get('skin_symptoms', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.8,
                'explanation': 'Nail pitting and changes are characteristic of PSA'
            },
            {
                'id': 'PSA003',
                'name': 'PSA Dactylitis',
                'condition': lambda facts: (
                    'Dactylitis (sausage digits)' in facts.get('psa_symptoms', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.9,
                'explanation': 'Dactylitis (sausage digits) is pathognomonic for PSA'
            },
            {
                'id': 'PSA004',
                'name': 'PSA Asymmetrical Pattern',
                'condition': lambda facts: (
                    'Asymmetrical joint involvement' in facts.get('psa_symptoms', []) or
                    facts.get('pain_pattern') == 'Asymmetrical'
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.7,
                'explanation': 'PSA typically has asymmetrical joint involvement'
            },
            {
                'id': 'PSA005',
                'name': 'PSA Enthesitis',
                'condition': lambda facts: (
                    'Enthesitis' in facts.get('psa_symptoms', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.8,
                'explanation': 'Enthesitis (tendon insertion inflammation) is characteristic of PSA'
            },
            {
                'id': 'PSA006',
                'name': 'PSA DIP Involvement',
                'condition': lambda facts: (
                    'Fingers (DIP)' in facts.get('joint_pain_locations', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.7,
                'explanation': 'DIP joint involvement distinguishes PSA from RA'
            },
            {
                'id': 'PSA007',
                'name': 'PSA Spinal Involvement',
                'condition': lambda facts: (
                    len(set(facts.get('joint_pain_locations', [])) & 
                        {'Spine (Cervical)', 'Spine (Lumbar)', 'Sacroiliac joints'}) >= 1
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.6,
                'explanation': 'Axial involvement occurs in PSA'
            },
            {
                'id': 'PSA008',
                'name': 'PSA Age of Onset',
                'condition': lambda facts: (
                    facts.get('age', 0) >= 20 and facts.get('age', 0) <= 50
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.5,
                'explanation': 'PSA typically develops in young to middle-aged adults'
            },
            {
                'id': 'PSA009',
                'name': 'PSA Eye Involvement',
                'condition': lambda facts: (
                    len(set(facts.get('eye_symptoms', [])) & 
                        {'Red eyes', 'Eye pain'}) >= 1
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.5,
                'explanation': 'Uveitis can occur in PSA'
            },
            {
                'id': 'PSA010',
                'name': 'PSA Family History',
                'condition': lambda facts: (
                    'Psoriatic Arthritis' in facts.get('family_history', []) or
                    'Psoriasis' in facts.get('comorbidities', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.6,
                'explanation': 'Strong genetic component in PSA'
            },
            {
                'id': 'PSA011',
                'name': 'PSA Morning Stiffness',
                'condition': lambda facts: (
                    facts.get('morning_stiffness') in ['30-60 minutes', '1-2 hours']
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.6,
                'explanation': 'Moderate morning stiffness is common in PSA'
            },
            {
                'id': 'PSA012',
                'name': 'PSA IBD Association',
                'condition': lambda facts: (
                    'IBD' in facts.get('comorbidities', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.6,
                'explanation': 'IBD is associated with PSA'
            },
            {
                'id': 'PSA013',
                'name': 'PSA Oligoarticular',
                'condition': lambda facts: (
                    len(facts.get('joint_pain_locations', [])) <= 4 and
                    len(facts.get('joint_pain_locations', [])) >= 2
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.6,
                'explanation': 'Oligoarticular pattern is common in PSA'
            },
            {
                'id': 'PSA014',
                'name': 'PSA Response to DMARDs',
                'condition': lambda facts: (
                    'DMARDs' in facts.get('medications', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.5,
                'explanation': 'PSA responds to DMARD therapy'
            },
            {
                'id': 'PSA015',
                'name': 'PSA Gender Balance',
                'condition': lambda facts: (
                    facts.get('gender') in ['Male', 'Female']
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.3,
                'explanation': 'PSA affects men and women equally'
            },
            {
                'id': 'PSA016',
                'name': 'PSA Fatigue',
                'condition': lambda facts: (
                    'Fatigue' in facts.get('constitutional_symptoms', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.4,
                'explanation': 'Fatigue is common in PSA'
            },
            {
                'id': 'PSA017',
                'name': 'PSA Joint Swelling',
                'condition': lambda facts: (
                    len(facts.get('joint_swelling', [])) >= 1 and
                    'None' not in facts.get('joint_swelling', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.6,
                'explanation': 'Joint swelling is characteristic of active PSA'
            },
            {
                'id': 'PSA018',
                'name': 'PSA Biologic Response',
                'condition': lambda facts: (
                    'Biologics' in facts.get('medications', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.6,
                'explanation': 'PSA often requires biologic therapy'
            },
            {
                'id': 'PSA019',
                'name': 'PSA Toe Involvement',
                'condition': lambda facts: (
                    'Toes' in facts.get('joint_pain_locations', [])
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.5,
                'explanation': 'Toe involvement is common in PSA'
            },
            {
                'id': 'PSA020',
                'name': 'PSA Chronic Course',
                'condition': lambda facts: (
                    facts.get('symptom_duration') in ['6 months - 1 year', '1-2 years', 'More than 2 years']
                ),
                'conclusion': 'psoriatic_arthritis',
                'weight': 0.5,
                'explanation': 'PSA typically has a chronic, persistent course'
            }
        ]
    
    def _get_ankylosing_spondylitis_rules(self):
        """Rules specific to Ankylosing Spondylitis diagnosis"""
        return [
            {
                'id': 'AS001',
                'name': 'AS Sacroiliac Joint Pain',
                'condition': lambda facts: (
                    'Sacroiliac joints' in facts.get('joint_pain_locations', [])
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.9,
                'explanation': 'Sacroiliac joint involvement is pathognomonic for AS'
            },
            {
                'id': 'AS002',
                'name': 'AS Young Male',
                'condition': lambda facts: (
                    facts.get('gender') == 'Male' and 
                    facts.get('age', 0) >= 15 and facts.get('age', 0) <= 40
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.7,
                'explanation': 'AS predominantly affects young men'
            },
            {
                'id': 'AS003',
                'name': 'AS Spinal Stiffness',
                'condition': lambda facts: (
                    facts.get('morning_stiffness') in ['1-2 hours', 'More than 2 hours'] and
                    len(set(facts.get('joint_pain_locations', [])) & 
                        {'Spine (Cervical)', 'Spine (Lumbar)'}) >= 1
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.8,
                'explanation': 'Prolonged morning stiffness with spinal involvement suggests AS'
            },
            {
                'id': 'AS004',
                'name': 'AS Improvement with Exercise',
                'condition': lambda facts: (
                    'After rest' in facts.get('pain_timing', [])
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.6,
                'explanation': 'AS pain improves with activity and worsens with rest'
            },
            {
                'id': 'AS005',
                'name': 'AS Eye Involvement',
                'condition': lambda facts: (
                    len(set(facts.get('eye_symptoms', [])) & 
                        {'Red eyes', 'Eye pain'}) >= 1
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.6,
                'explanation': 'Acute anterior uveitis occurs in 25-30% of AS patients'
            },
            {
                'id': 'AS006',
                'name': 'AS Limited ROM',
                'condition': lambda facts: (
                    facts.get('range_of_motion') in ['Moderately limited', 'Severely limited']
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.7,
                'explanation': 'Progressive loss of spinal mobility is characteristic of AS'
            },
            {
                'id': 'AS007',
                'name': 'AS Chronic Course',
                'condition': lambda facts: (
                    facts.get('symptom_duration') in ['1-2 years', 'More than 2 years']
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.6,
                'explanation': 'AS typically has an insidious, chronic course'
            },
            {
                'id': 'AS008',
                'name': 'AS Family History',
                'condition': lambda facts: (
                    'Ankylosing Spondylitis' in facts.get('family_history', [])
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.7,
                'explanation': 'Strong genetic component (HLA-B27 association)'
            },
            {
                'id': 'AS009',
                'name': 'AS Night Pain',
                'condition': lambda facts: (
                    'Night' in facts.get('pain_timing', [])
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.6,
                'explanation': 'Inflammatory back pain often disturbs sleep'
            },
            {
                'id': 'AS010',
                'name': 'AS IBD Association',
                'condition': lambda facts: (
                    'IBD' in facts.get('comorbidities', [])
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.6,
                'explanation': 'IBD is associated with AS in 5-10% of cases'
            },
            {
                'id': 'AS011',
                'name': 'AS Peripheral Joint',
                'condition': lambda facts: (
                    len(set(facts.get('joint_pain_locations', [])) & 
                        {'Hips', 'Shoulders', 'Knees'}) >= 1
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.5,
                'explanation': 'Peripheral arthritis can occur in AS'
            },
            {
                'id': 'AS012',
                'name': 'AS Fatigue',
                'condition': lambda facts: (
                    'Fatigue' in facts.get('constitutional_symptoms', [])
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.4,
                'explanation': 'Systemic inflammation causes fatigue in AS'
            },
            {
                'id': 'AS013',
                'name': 'AS NSAID Response',
                'condition': lambda facts: (
                    'NSAIDs' in facts.get('medications', [])
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.5,
                'explanation': 'Good response to NSAIDs is characteristic of AS'
            },
            {
                'id': 'AS014',
                'name': 'AS Morning Symptoms',
                'condition': lambda facts: (
                    'Morning' in facts.get('pain_timing', [])
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.6,
                'explanation': 'Morning pain and stiffness are typical of inflammatory back pain'
            },
            {
                'id': 'AS015',
                'name': 'AS Gradual Onset',
                'condition': lambda facts: (
                    facts.get('symptom_duration') in ['3-6 months', '6 months - 1 year']
                ),
                'conclusion': 'ankylosing_spondylitis',
                'weight': 0.5,
                'explanation': 'AS typically has gradual, insidious onset'
            }
        ]
    
    def _get_general_arthritis_rules(self):
        """General rules applicable to multiple arthritis types"""
        return [
            {
                'id': 'GEN001',
                'name': 'Inflammatory vs Mechanical',
                'condition': lambda facts: (
                    facts.get('morning_stiffness') in ['1-2 hours', 'More than 2 hours']
                ),
                'conclusion': 'inflammatory_arthritis',
                'weight': 0.8,
                'explanation': 'Prolonged morning stiffness indicates inflammatory arthritis'
            },
            {
                'id': 'GEN002',
                'name': 'Mechanical Arthritis Pattern',
                'condition': lambda facts: (
                    'After activity' in facts.get('pain_timing', []) and
                    facts.get('morning_stiffness') in ['None', 'Less than 30 minutes']
                ),
                'conclusion': 'mechanical_arthritis',
                'weight': 0.7,
                'explanation': 'Activity-related pain with minimal morning stiffness suggests mechanical arthritis'
            },
            {
                'id': 'GEN003',
                'name': 'Polyarticular Pattern',
                'condition': lambda facts: (
                    len(facts.get('joint_pain_locations', [])) >= 5
                ),
                'conclusion': 'polyarticular_arthritis',
                'weight': 0.7,
                'explanation': 'Multiple joint involvement suggests systemic arthritis'
            },
            {
                'id': 'GEN004',
                'name': 'Monoarticular Pattern',
                'condition': lambda facts: (
                    len(facts.get('joint_pain_locations', [])) == 1
                ),
                'conclusion': 'monoarticular_arthritis',
                'weight': 0.6,
                'explanation': 'Single joint involvement may suggest infection, crystal arthropathy, or trauma'
            },
            {
                'id': 'GEN005',
                'name': 'Inflammatory Joint Signs',
                'condition': lambda facts: (
                    len(facts.get('joint_swelling', [])) >= 1 and
                    len(facts.get('joint_warmth', [])) >= 1 and
                    'None' not in facts.get('joint_swelling', []) and
                    'None' not in facts.get('joint_warmth', [])
                ),
                'conclusion': 'inflammatory_arthritis',
                'weight': 0.8,
                'explanation': 'Joint swelling and warmth indicate active inflammation'
            },
            {
                'id': 'GEN006',
                'name': 'Age-Related Arthritis',
                'condition': lambda facts: (
                    facts.get('age', 0) >= 65
                ),
                'conclusion': 'age_related_arthritis',
                'weight': 0.6,
                'explanation': 'Advanced age increases likelihood of degenerative arthritis'
            },
            {
                'id': 'GEN007',
                'name': 'High Activity Impact',
                'condition': lambda facts: (
                    facts.get('activity_level') in ['High', 'Very High'] and
                    len(facts.get('previous_injuries', [])) >= 1
                ),
                'conclusion': 'activity_related_arthritis',
                'weight': 0.6,
                'explanation': 'High activity levels with injuries predispose to arthritis'
            },
            {
                'id': 'GEN008',
                'name': 'Systemic Inflammation',
                'condition': lambda facts: (
                    len(set(facts.get('constitutional_symptoms', [])) & 
                        {'Fatigue', 'Fever', 'Weight loss'}) >= 2
                ),
                'conclusion': 'systemic_arthritis',
                'weight': 0.7,
                'explanation': 'Systemic symptoms suggest inflammatory arthritis with systemic involvement'
            },
            {
                'id': 'GEN009',
                'name': 'Weather Sensitivity',
                'condition': lambda facts: (
                    'Weather changes' in facts.get('pain_timing', [])
                ),
                'conclusion': 'weather_sensitive_arthritis',
                'weight': 0.4,
                'explanation': 'Weather sensitivity is common in various arthritis types'
            },
            {
                'id': 'GEN010',
                'name': 'Chronic Pain Syndrome',
                'condition': lambda facts: (
                    facts.get('pain_intensity', 0) >= 6 and
                    facts.get('symptom_duration') in ['1-2 years', 'More than 2 years']
                ),
                'conclusion': 'chronic_arthritis',
                'weight': 0.6,
                'explanation': 'Chronic, persistent pain suggests established arthritis'
            },
            {
                'id': 'GEN011',
                'name': 'Medication Response Pattern',
                'condition': lambda facts: (
                    'NSAIDs' in facts.get('medications', [])
                ),
                'conclusion': 'inflammatory_responsive',
                'weight': 0.5,
                'explanation': 'NSAID use suggests inflammatory component'
            },
            {
                'id': 'GEN012',
                'name': 'Occupational Risk',
                'condition': lambda facts: (
                    facts.get('occupation') in ['Physical Labor', 'Sports/Athletic']
                ),
                'conclusion': 'occupational_arthritis',
                'weight': 0.5,
                'explanation': 'Occupational factors contribute to arthritis development'
            },
            {
                'id': 'GEN013',
                'name': 'Sleep Disruption Pattern',
                'condition': lambda facts: (
                    'Sleep disturbance' in facts.get('constitutional_symptoms', [])
                ),
                'conclusion': 'pain_related_sleep_disorder',
                'weight': 0.4,
                'explanation': 'Sleep disruption indicates significant pain impact'
            },
            {
                'id': 'GEN014',
                'name': 'Functional Impairment',
                'condition': lambda facts: (
                    facts.get('range_of_motion') in ['Moderately limited', 'Severely limited']
                ),
                'conclusion': 'functionally_significant_arthritis',
                'weight': 0.7,
                'explanation': 'Limited range of motion indicates functional impairment'
            },
            {
                'id': 'GEN015',
                'name': 'Multiple System Involvement',
                'condition': lambda facts: (
                    len(facts.get('eye_symptoms', [])) >= 1 and
                    len(facts.get('skin_symptoms', [])) >= 1 and
                    'None' not in facts.get('eye_symptoms', []) and
                    'None' not in facts.get('skin_symptoms', [])
                ),
                'conclusion': 'multisystem_arthritis',
                'weight': 0.6,
                'explanation': 'Multi-system involvement suggests systemic autoimmune arthritis'
            }
        ]
    
    def _initialize_facts(self):
        """Initialize general medical facts"""
        return {
            'arthritis_types': [
                'rheumatoid_arthritis',
                'osteoarthritis', 
                'gout',
                'psoriatic_arthritis',
                'ankylosing_spondylitis',
                'juvenile_arthritis',
                'reactive_arthritis',
                'infectious_arthritis'
            ],
            'age_factors': {
                'juvenile_arthritis': (0, 16),
                'rheumatoid_arthritis': (20, 60),
                'osteoarthritis': (45, 100),
                'gout': (30, 70),
                'ankylosing_spondylitis': (15, 40)
            },
            'gender_predominance': {
                'rheumatoid_arthritis': 'Female',
                'osteoarthritis': 'Female',
                'gout': 'Male',
                'ankylosing_spondylitis': 'Male',
                'psoriatic_arthritis': 'Equal'
            }
        }
    
    def get_rules_by_conclusion(self, conclusion):
        """Get all rules that conclude a specific diagnosis"""
        return [rule for rule in self.rules if rule['conclusion'] == conclusion]
    
    def get_rule_by_id(self, rule_id):
        """Get a specific rule by ID"""
        return next((rule for rule in self.rules if rule['id'] == rule_id), None)
    
    def get_all_conclusions(self):
        """Get all possible conclusions from the knowledge base"""
        conclusions = set()
        for rule in self.rules:
            conclusions.add(rule['conclusion'])
        return list(conclusions)
