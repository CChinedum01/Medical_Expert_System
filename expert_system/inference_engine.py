"""
Forward Chaining Inference Engine for Arthritis Diagnosis Expert System
"""

from .knowledge_base import ArthritisKnowledgeBase
from .facts import PatientFacts
import logging
from collections import defaultdict

class ArthritisExpertSystem:
    """
    Main expert system class implementing forward chaining inference
    """
    
    def __init__(self):
        self.knowledge_base = ArthritisKnowledgeBase()
        self.working_memory = {}
        self.fired_rules = []
        self.confidence_scores = defaultdict(float)
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def diagnose(self, patient_facts):
        """
        Main diagnosis method using forward chaining
        
        Args:
            patient_facts (PatientFacts): Patient data and symptoms
            
        Returns:
            dict: Comprehensive diagnosis results
        """
        self.logger.info("Starting arthritis diagnosis analysis...")
        
        # Initialize working memory with patient facts
        self.working_memory = patient_facts.get_all_facts()
        self.fired_rules = []
        self.confidence_scores = defaultdict(float)
        
        # Run forward chaining inference
        self._forward_chain()
        
        # Generate diagnosis results
        results = self._generate_diagnosis_results()
        
        self.logger.info(f"Diagnosis completed. {len(self.fired_rules)} rules fired.")
        
        return results
    
    def _forward_chain(self):
        """
        Forward chaining algorithm implementation
        """
        max_iterations = 100  # Prevent infinite loops
        iteration = 0
        
        while iteration < max_iterations:
            iteration += 1
            rules_fired_this_iteration = False
            
            # Check each rule in the knowledge base
            for rule in self.knowledge_base.rules:
                if not self._rule_already_fired(rule):
                    if self._evaluate_rule_condition(rule):
                        self._fire_rule(rule)
                        rules_fired_this_iteration = True
            
            # Stop if no new rules fired
            if not rules_fired_this_iteration:
                break
        
        self.logger.info(f"Forward chaining completed in {iteration} iterations")
    
    def _rule_already_fired(self, rule):
        """Check if a rule has already been fired"""
        return any(fired_rule['id'] == rule['id'] for fired_rule in self.fired_rules)
    
    def _evaluate_rule_condition(self, rule):
        """
        Evaluate if a rule's condition is satisfied
        
        Args:
            rule (dict): Rule to evaluate
            
        Returns:
            bool: True if condition is satisfied
        """
        try:
            return rule['condition'](self.working_memory)
        except Exception as e:
            self.logger.warning(f"Error evaluating rule {rule['id']}: {e}")
            return False
    
    def _fire_rule(self, rule):
        """
        Fire a rule and update working memory
        
        Args:
            rule (dict): Rule to fire
        """
        self.logger.debug(f"Firing rule: {rule['id']} - {rule['name']}")
        
        # Add to fired rules
        fired_rule_info = {
            'id': rule['id'],
            'rule_name': rule['name'],
            'condition': self._get_rule_condition_description(rule),
            'conclusion': rule['conclusion'],
            'weight': rule['weight'],
            'explanation': rule.get('explanation', '')
        }
        self.fired_rules.append(fired_rule_info)
        
        # Update confidence scores
        conclusion = rule['conclusion']
        weight = rule['weight']
        
        # Apply confidence combination using modified Dempster-Shafer theory
        current_confidence = self.confidence_scores[conclusion]
        new_confidence = current_confidence + weight * (1 - current_confidence)
        self.confidence_scores[conclusion] = min(new_confidence, 1.0)
        
        # Add conclusion to working memory
        self.working_memory[f"diagnosed_{conclusion}"] = True
        self.working_memory[f"confidence_{conclusion}"] = new_confidence
    
    def _get_rule_condition_description(self, rule):
        """Generate a human-readable description of rule conditions"""
        # This is a simplified version - could be expanded for more detailed descriptions
        return f"Rule {rule['id']} conditions met based on patient symptoms and data"
    
    def _generate_diagnosis_results(self):
        """
        Generate comprehensive diagnosis results
        
        Returns:
            dict: Formatted diagnosis results
        """
        # Sort diagnoses by confidence score
        sorted_diagnoses = sorted(
            self.confidence_scores.items(), 
            key=lambda x: x[1], 
            reverse=True
        )
        
        # Prepare detailed results
        results = {
            'primary_diagnosis': None,
            'primary_confidence': 0.0,
            'all_diagnoses': [],
            'fired_rules': self.fired_rules,
            'total_rules_fired': len(self.fired_rules),
            'severity_assessment': self._assess_severity(),
            'recommendations': self._generate_recommendations(),
            'diagnostic_summary': self._generate_diagnostic_summary()
        }
        
        # Format all diagnoses
        for diagnosis, confidence in sorted_diagnoses:
            diagnosis_info = {
                'diagnosis': self._format_diagnosis_name(diagnosis),
                'confidence': round(confidence * 100, 1),
                'confidence_level': self._get_confidence_level(confidence),
                'supporting_rules': len([r for r in self.fired_rules if r['conclusion'] == diagnosis])
            }
            results['all_diagnoses'].append(diagnosis_info)
        
        # Set primary diagnosis
        if sorted_diagnoses:
            primary_diagnosis, primary_confidence = sorted_diagnoses[0]
            results['primary_diagnosis'] = self._format_diagnosis_name(primary_diagnosis)
            results['primary_confidence'] = round(primary_confidence * 100, 1)
        
        return results
    
    def _format_diagnosis_name(self, diagnosis):
        """Format diagnosis name for display"""
        name_mapping = {
            'rheumatoid_arthritis': 'Rheumatoid Arthritis',
            'osteoarthritis': 'Osteoarthritis',
            'gout': 'Gout',
            'psoriatic_arthritis': 'Psoriatic Arthritis',
            'ankylosing_spondylitis': 'Ankylosing Spondylitis',
            'juvenile_arthritis': 'Juvenile Arthritis',
            'reactive_arthritis': 'Reactive Arthritis',
            'infectious_arthritis': 'Infectious Arthritis',
            'inflammatory_arthritis': 'Inflammatory Arthritis (Unspecified)',
            'mechanical_arthritis': 'Mechanical/Degenerative Arthritis',
            'polyarticular_arthritis': 'Polyarticular Arthritis',
            'monoarticular_arthritis': 'Monoarticular Arthritis',
            'systemic_arthritis': 'Systemic Arthritis',
            'chronic_arthritis': 'Chronic Arthritis'
        }
        return name_mapping.get(diagnosis, diagnosis.replace('_', ' ').title())
    
    def _get_confidence_level(self, confidence):
        """Convert numeric confidence to descriptive level"""
        if confidence >= 0.8:
            return "Very High"
        elif confidence >= 0.6:
            return "High"
        elif confidence >= 0.4:
            return "Moderate"
        elif confidence >= 0.2:
            return "Low"
        else:
            return "Very Low"
    
    def _assess_severity(self):
        """Assess overall severity based on symptoms and findings"""
        pain_intensity = self.working_memory.get('pain_intensity', 0)
        functional_impact = self.working_memory.get('range_of_motion', 'Normal')
        systemic_symptoms = len(self.working_memory.get('constitutional_symptoms', []))
        
        # Calculate severity score
        severity_score = 0
        
        # Pain component
        if pain_intensity >= 8:
            severity_score += 3
        elif pain_intensity >= 6:
            severity_score += 2
        elif pain_intensity >= 4:
            severity_score += 1
        
        # Functional component
        if functional_impact == 'Severely limited':
            severity_score += 3
        elif functional_impact == 'Moderately limited':
            severity_score += 2
        elif functional_impact == 'Mildly limited':
            severity_score += 1
        
        # Systemic component
        if systemic_symptoms >= 3:
            severity_score += 2
        elif systemic_symptoms >= 2:
            severity_score += 1
        
        # Convert to descriptive assessment
        if severity_score >= 6:
            return "Severe"
        elif severity_score >= 4:
            return "Moderate"
        elif severity_score >= 2:
            return "Mild"
        else:
            return "Minimal"
    
    def _generate_recommendations(self):
        """Generate treatment and management recommendations"""
        recommendations = []
        
        # Get primary diagnosis
        if self.confidence_scores:
            primary_diagnosis = max(self.confidence_scores.items(), key=lambda x: x[1])[0]
            primary_confidence = self.confidence_scores[primary_diagnosis]
            
            # General recommendations
            if primary_confidence >= 0.7:
                recommendations.append(
                    f"Strong evidence suggests {self._format_diagnosis_name(primary_diagnosis)}. "
                    "Recommend referral to rheumatologist for definitive diagnosis and treatment planning."
                )
            else:
                recommendations.append(
                    "Multiple arthritis types are possible. Recommend comprehensive rheumatological evaluation "
                    "including laboratory tests and imaging studies."
                )
            
            # Specific recommendations based on diagnosis
            if primary_diagnosis == 'rheumatoid_arthritis':
                recommendations.extend([
                    "Consider laboratory tests: RF, anti-CCP antibodies, ESR, CRP",
                    "Early DMARD therapy initiation may be beneficial",
                    "Monitor for extra-articular manifestations"
                ])
            elif primary_diagnosis == 'osteoarthritis':
                recommendations.extend([
                    "Weight management and physical therapy are first-line treatments",
                    "Consider joint imaging (X-rays) to assess structural damage",
                    "NSAIDs for symptom management with gastroprotection if needed"
                ])
            elif primary_diagnosis == 'gout':
                recommendations.extend([
                    "Serum uric acid level measurement recommended",
                    "Dietary modifications: reduce purine intake",
                    "Consider urate-lowering therapy for recurrent attacks"
                ])
            elif primary_diagnosis == 'psoriatic_arthritis':
                recommendations.extend([
                    "Dermatology consultation for psoriasis management",
                    "Consider DMARD therapy, particularly methotrexate",
                    "Screen for nail changes and enthesitis"
                ])
            elif primary_diagnosis == 'ankylosing_spondylitis':
                recommendations.extend([
                    "HLA-B27 testing may be informative",
                    "MRI of sacroiliac joints for early detection",
                    "Regular exercise and physiotherapy are crucial"
                ])
        
        # General lifestyle recommendations
        recommendations.extend([
            "Regular low-impact exercise to maintain joint mobility",
            "Maintain healthy weight to reduce joint stress",
            "Consider occupational therapy for joint protection strategies"
        ])
        
        return recommendations
    
    def _generate_diagnostic_summary(self):
        """Generate a summary of the diagnostic process"""
        total_rules = len(self.knowledge_base.rules)
        fired_rules = len(self.fired_rules)
        
        summary = f"""
        Diagnostic Analysis Summary:
        - Total knowledge base rules: {total_rules}
        - Rules triggered: {fired_rules}
        - Rule activation rate: {(fired_rules/total_rules)*100:.1f}%
        - Diagnostic categories evaluated: {len(self.confidence_scores)}
        """
        
        if self.confidence_scores:
            highest_confidence = max(self.confidence_scores.values()) * 100
            summary += f"\n        - Highest diagnostic confidence: {highest_confidence:.1f}%"
        
        return summary.strip()
    
    def get_rule_explanation(self, rule_id):
        """Get detailed explanation for a specific rule"""
        rule = self.knowledge_base.get_rule_by_id(rule_id)
        if rule:
            return {
                'id': rule['id'],
                'name': rule['name'],
                'explanation': rule.get('explanation', 'No explanation available'),
                'weight': rule['weight'],
                'conclusion': rule['conclusion']
            }
        return None
    
    def get_diagnosis_certainty_factors(self):
        """Get certainty factors for all possible diagnoses"""
        return dict(self.confidence_scores)
