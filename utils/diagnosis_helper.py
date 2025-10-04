"""
Diagnosis Helper Utilities for Arthritis Expert System
Provides helper functions for diagnosis processing and report generation
"""

import pandas as pd
import numpy as np
from datetime import datetime
import json

class DiagnosisHelper:
    """
    Helper class for diagnosis-related operations
    """
    
    @staticmethod
    def generate_report(patient_data, diagnosis_results):
        """
        Generate a comprehensive diagnostic report
        
        Args:
            patient_data (dict): Patient information and symptoms
            diagnosis_results (dict): Results from the expert system
            
        Returns:
            str: Formatted diagnostic report
        """
        report_lines = []
        
        # Header
        report_lines.append("=" * 70)
        report_lines.append("ARTHRITIS DIAGNOSTIC EXPERT SYSTEM REPORT")
        report_lines.append("=" * 70)
        report_lines.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append("")
        
        # Patient Demographics
        report_lines.append("PATIENT INFORMATION")
        report_lines.append("-" * 30)
        report_lines.append(f"Age: {patient_data.get('age', 'Not specified')} years")
        report_lines.append(f"Gender: {patient_data.get('gender', 'Not specified')}")
        report_lines.append(f"Weight: {patient_data.get('weight', 'Not specified')} kg")
        report_lines.append(f"Height: {patient_data.get('height', 'Not specified')} cm")
        
        # Calculate BMI if available
        weight = patient_data.get('weight', 0)
        height = patient_data.get('height', 0)
        if weight > 0 and height > 0:
            bmi = weight / ((height / 100) ** 2)
            report_lines.append(f"BMI: {bmi:.1f}")
        
        report_lines.append(f"Occupation: {patient_data.get('occupation', 'Not specified')}")
        report_lines.append(f"Activity Level: {patient_data.get('activity_level', 'Not specified')}")
        report_lines.append("")
        
        # Medical History
        report_lines.append("MEDICAL HISTORY")
        report_lines.append("-" * 30)
        family_history = patient_data.get('family_history', [])
        if family_history and 'None' not in family_history:
            report_lines.append(f"Family History: {', '.join(family_history)}")
        else:
            report_lines.append("Family History: None reported")
        
        previous_injuries = patient_data.get('previous_injuries', [])
        if previous_injuries and 'None' not in previous_injuries:
            report_lines.append(f"Previous Injuries: {', '.join(previous_injuries)}")
        else:
            report_lines.append("Previous Injuries: None reported")
        
        medications = patient_data.get('medications', [])
        if medications and 'None' not in medications:
            report_lines.append(f"Current Medications: {', '.join(medications)}")
        else:
            report_lines.append("Current Medications: None reported")
        
        comorbidities = patient_data.get('comorbidities', [])
        if comorbidities and 'None' not in comorbidities:
            report_lines.append(f"Comorbidities: {', '.join(comorbidities)}")
        else:
            report_lines.append("Comorbidities: None reported")
        
        report_lines.append("")
        
        # Symptom Assessment
        report_lines.append("SYMPTOM ASSESSMENT")
        report_lines.append("-" * 30)
        report_lines.append(f"Symptom Duration: {patient_data.get('symptom_duration', 'Not specified')}")
        report_lines.append(f"Pain Intensity (0-10): {patient_data.get('pain_intensity', 'Not specified')}")
        report_lines.append(f"Pain Pattern: {patient_data.get('pain_pattern', 'Not specified')}")
        report_lines.append(f"Morning Stiffness: {patient_data.get('morning_stiffness', 'Not specified')}")
        report_lines.append(f"Range of Motion: {patient_data.get('range_of_motion', 'Not specified')}")
        
        joint_locations = patient_data.get('joint_pain_locations', [])
        if joint_locations:
            report_lines.append(f"Affected Joints: {', '.join(joint_locations)}")
        
        pain_timing = patient_data.get('pain_timing', [])
        if pain_timing:
            report_lines.append(f"Pain Timing: {', '.join(pain_timing)}")
        
        report_lines.append("")
        
        # Physical Findings
        report_lines.append("PHYSICAL FINDINGS")
        report_lines.append("-" * 30)
        
        joint_swelling = patient_data.get('joint_swelling', [])
        if joint_swelling and 'None' not in joint_swelling:
            report_lines.append(f"Joint Swelling: {', '.join(joint_swelling)}")
        
        joint_warmth = patient_data.get('joint_warmth', [])
        if joint_warmth and 'None' not in joint_warmth:
            report_lines.append(f"Joint Warmth: {', '.join(joint_warmth)}")
        
        joint_redness = patient_data.get('joint_redness', [])
        if joint_redness and 'None' not in joint_redness:
            report_lines.append(f"Joint Redness: {', '.join(joint_redness)}")
        
        joint_deformity = patient_data.get('joint_deformity', [])
        if joint_deformity and 'None' not in joint_deformity:
            report_lines.append(f"Joint Deformity: {', '.join(joint_deformity)}")
        
        report_lines.append("")
        
        # Systemic Symptoms
        report_lines.append("SYSTEMIC SYMPTOMS")
        report_lines.append("-" * 30)
        
        constitutional_symptoms = patient_data.get('constitutional_symptoms', [])
        if constitutional_symptoms and 'None' not in constitutional_symptoms:
            report_lines.append(f"Constitutional: {', '.join(constitutional_symptoms)}")
        
        skin_symptoms = patient_data.get('skin_symptoms', [])
        if skin_symptoms and 'None' not in skin_symptoms:
            report_lines.append(f"Skin: {', '.join(skin_symptoms)}")
        
        eye_symptoms = patient_data.get('eye_symptoms', [])
        if eye_symptoms and 'None' not in eye_symptoms:
            report_lines.append(f"Eyes: {', '.join(eye_symptoms)}")
        
        other_symptoms = patient_data.get('other_symptoms', [])
        if other_symptoms and 'None' not in other_symptoms:
            report_lines.append(f"Other: {', '.join(other_symptoms)}")
        
        report_lines.append("")
        
        # Expert System Analysis
        report_lines.append("EXPERT SYSTEM ANALYSIS")
        report_lines.append("-" * 30)
        report_lines.append(f"Total Rules in Knowledge Base: 120+")
        report_lines.append(f"Rules Triggered: {diagnosis_results.get('total_rules_fired', 0)}")
        report_lines.append(f"Inference Method: Forward Chaining")
        report_lines.append("")
        
        # Primary Diagnosis
        primary_diagnosis = diagnosis_results.get('primary_diagnosis', 'Undetermined')
        primary_confidence = diagnosis_results.get('primary_confidence', 0)
        
        report_lines.append("PRIMARY DIAGNOSIS")
        report_lines.append("-" * 30)
        report_lines.append(f"Diagnosis: {primary_diagnosis}")
        report_lines.append(f"Confidence: {primary_confidence}% ({DiagnosisHelper._get_confidence_description(primary_confidence)})")
        report_lines.append(f"Severity Assessment: {diagnosis_results.get('severity_assessment', 'Not determined')}")
        report_lines.append("")
        
        # All Diagnoses
        all_diagnoses = diagnosis_results.get('all_diagnoses', [])
        if len(all_diagnoses) > 1:
            report_lines.append("DIFFERENTIAL DIAGNOSES")
            report_lines.append("-" * 30)
            for i, diagnosis in enumerate(all_diagnoses[:5], 1):  # Top 5 diagnoses
                report_lines.append(f"{i}. {diagnosis['diagnosis']}: {diagnosis['confidence']}% confidence")
                report_lines.append(f"   Supporting rules: {diagnosis['supporting_rules']}")
            report_lines.append("")
        
        # Rule Analysis
        fired_rules = diagnosis_results.get('fired_rules', [])
        if fired_rules:
            report_lines.append("KEY DIAGNOSTIC RULES TRIGGERED")
            report_lines.append("-" * 30)
            
            # Group rules by conclusion
            rules_by_conclusion = {}
            for rule in fired_rules:
                conclusion = rule.get('conclusion', 'Unknown')
                if conclusion not in rules_by_conclusion:
                    rules_by_conclusion[conclusion] = []
                rules_by_conclusion[conclusion].append(rule)
            
            # Show top rules for each diagnosis
            for conclusion, rules in rules_by_conclusion.items():
                if any(d['diagnosis'].lower().replace(' ', '_') == conclusion for d in all_diagnoses):
                    formatted_conclusion = DiagnosisHelper._format_diagnosis_name(conclusion)
                    report_lines.append(f"\n{formatted_conclusion} Rules:")
                    
                    # Sort by weight and show top 3
                    sorted_rules = sorted(rules, key=lambda x: x.get('weight', 0), reverse=True)[:3]
                    for rule in sorted_rules:
                        weight = rule.get('weight', 0)
                        rule_name = rule.get('rule_name', 'Unknown Rule')
                        explanation = rule.get('explanation', 'No explanation available')
                        report_lines.append(f"  • {rule_name} (Weight: {weight})")
                        report_lines.append(f"    {explanation}")
        
        report_lines.append("")
        
        # Recommendations
        recommendations = diagnosis_results.get('recommendations', [])
        if recommendations:
            report_lines.append("RECOMMENDATIONS")
            report_lines.append("-" * 30)
            for i, rec in enumerate(recommendations, 1):
                report_lines.append(f"{i}. {rec}")
            report_lines.append("")
        
        # Clinical Notes
        report_lines.append("CLINICAL NOTES")
        report_lines.append("-" * 30)
        report_lines.append("This diagnostic report is generated by an AI expert system")
        report_lines.append("and is intended as a clinical decision support tool.")
        report_lines.append("It should not replace professional medical judgment.")
        report_lines.append("")
        report_lines.append("Key Considerations:")
        
        # Add specific clinical notes based on findings
        if primary_confidence < 60:
            report_lines.append("• Low diagnostic confidence suggests need for additional testing")
        
        if len(all_diagnoses) > 3:
            report_lines.append("• Multiple possible diagnoses - comprehensive evaluation recommended")
        
        if diagnosis_results.get('severity_assessment') in ['Moderate', 'Severe']:
            report_lines.append("• Significant symptom severity - prompt specialist referral advised")
        
        report_lines.append("• Laboratory tests and imaging studies may be necessary for confirmation")
        report_lines.append("• Follow-up assessment recommended to monitor symptom progression")
        
        report_lines.append("")
        report_lines.append("=" * 70)
        report_lines.append("END OF REPORT")
        report_lines.append("=" * 70)
        
        return "\n".join(report_lines)
    
    @staticmethod
    def _get_confidence_description(confidence):
        """Convert numeric confidence to descriptive text"""
        if confidence >= 80:
            return "Very High Confidence"
        elif confidence >= 60:
            return "High Confidence"
        elif confidence >= 40:
            return "Moderate Confidence"
        elif confidence >= 20:
            return "Low Confidence"
        else:
            return "Very Low Confidence"
    
    @staticmethod
    def _format_diagnosis_name(diagnosis):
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
            'inflammatory_arthritis': 'Inflammatory Arthritis',
            'mechanical_arthritis': 'Mechanical Arthritis',
            'polyarticular_arthritis': 'Polyarticular Arthritis',
            'monoarticular_arthritis': 'Monoarticular Arthritis',
            'systemic_arthritis': 'Systemic Arthritis',
            'chronic_arthritis': 'Chronic Arthritis'
        }
        return name_mapping.get(diagnosis, diagnosis.replace('_', ' ').title())
    
    @staticmethod
    def calculate_diagnostic_accuracy_metrics(diagnosis_results):
        """
        Calculate various diagnostic accuracy metrics
        
        Args:
            diagnosis_results (dict): Results from expert system
            
        Returns:
            dict: Accuracy metrics
        """
        all_diagnoses = diagnosis_results.get('all_diagnoses', [])
        
        if not all_diagnoses:
            return {}
        
        # Calculate confidence distribution
        confidences = [d['confidence'] for d in all_diagnoses]
        
        metrics = {
            'highest_confidence': max(confidences) if confidences else 0,
            'lowest_confidence': min(confidences) if confidences else 0,
            'average_confidence': sum(confidences) / len(confidences) if confidences else 0,
            'confidence_spread': max(confidences) - min(confidences) if confidences else 0,
            'diagnoses_above_threshold': len([c for c in confidences if c >= 50]),
            'diagnostic_certainty_index': DiagnosisHelper._calculate_certainty_index(confidences)
        }
        
        return metrics
    
    @staticmethod
    def _calculate_certainty_index(confidences):
        """
        Calculate a diagnostic certainty index based on confidence distribution
        Higher values indicate more certain diagnosis
        """
        if not confidences:
            return 0
        
        # Normalize confidences to 0-1 range
        normalized = [c / 100 for c in confidences]
        
        # Calculate entropy-based certainty
        entropy = 0
        for conf in normalized:
            if conf > 0:
                entropy -= conf * np.log2(conf)
        
        # Convert to certainty index (0-1, higher = more certain)
        max_entropy = np.log2(len(normalized)) if len(normalized) > 1 else 1
        certainty = 1 - (entropy / max_entropy) if max_entropy > 0 else 0
        
        return round(certainty * 100, 1)
    
    @staticmethod
    def generate_summary_statistics(diagnosis_results):
        """
        Generate summary statistics for the diagnosis session
        
        Args:
            diagnosis_results (dict): Results from expert system
            
        Returns:
            dict: Summary statistics
        """
        fired_rules = diagnosis_results.get('fired_rules', [])
        all_diagnoses = diagnosis_results.get('all_diagnoses', [])
        
        stats = {
            'session_statistics': {
                'total_rules_evaluated': 120,  # Total in knowledge base
                'rules_triggered': len(fired_rules),
                'rule_trigger_rate': (len(fired_rules) / 120) * 100,
                'diagnoses_considered': len(all_diagnoses),
                'primary_confidence': diagnosis_results.get('primary_confidence', 0)
            },
            'rule_distribution': {},
            'confidence_analysis': DiagnosisHelper.calculate_diagnostic_accuracy_metrics(diagnosis_results)
        }
        
        # Analyze rule distribution by diagnosis
        rule_counts = {}
        for rule in fired_rules:
            conclusion = rule.get('conclusion', 'unknown')
            rule_counts[conclusion] = rule_counts.get(conclusion, 0) + 1
        
        stats['rule_distribution'] = rule_counts
        
        return stats
    
    @staticmethod
    def export_diagnosis_data(patient_data, diagnosis_results, format='json'):
        """
        Export diagnosis data in various formats
        
        Args:
            patient_data (dict): Patient information
            diagnosis_results (dict): Diagnosis results
            format (str): Export format ('json', 'csv')
            
        Returns:
            str: Formatted data for export
        """
        export_data = {
            'timestamp': datetime.now().isoformat(),
            'patient_data': patient_data,
            'diagnosis_results': diagnosis_results,
            'summary_statistics': DiagnosisHelper.generate_summary_statistics(diagnosis_results)
        }
        
        if format.lower() == 'json':
            return json.dumps(export_data, indent=2, default=str)
        elif format.lower() == 'csv':
            # Create CSV format for diagnoses
            csv_lines = []
            csv_lines.append("Diagnosis,Confidence,Supporting_Rules")
            
            for diagnosis in diagnosis_results.get('all_diagnoses', []):
                csv_lines.append(f"{diagnosis['diagnosis']},{diagnosis['confidence']},{diagnosis['supporting_rules']}")
            
            return '\n'.join(csv_lines)
        else:
            return str(export_data)
    
    @staticmethod
    def validate_diagnosis_consistency(diagnosis_results):
        """
        Validate consistency of diagnosis results
        
        Args:
            diagnosis_results (dict): Results to validate
            
        Returns:
            dict: Validation results
        """
        validation = {
            'is_valid': True,
            'issues': [],
            'warnings': []
        }
        
        all_diagnoses = diagnosis_results.get('all_diagnoses', [])
        
        # Check for conflicting high-confidence diagnoses
        high_confidence_diagnoses = [d for d in all_diagnoses if d['confidence'] >= 70]
        
        conflicting_pairs = [
            ('Rheumatoid Arthritis', 'Osteoarthritis'),
            ('Gout', 'Rheumatoid Arthritis'),
            ('Inflammatory Arthritis', 'Mechanical Arthritis')
        ]
        
        for diag1, diag2 in conflicting_pairs:
            if (any(d['diagnosis'] == diag1 for d in high_confidence_diagnoses) and
                any(d['diagnosis'] == diag2 for d in high_confidence_diagnoses)):
                validation['warnings'].append(f"High confidence in potentially conflicting diagnoses: {diag1} and {diag2}")
        
        # Check confidence sum (shouldn't exceed reasonable bounds)
        total_confidence = sum(d['confidence'] for d in all_diagnoses)
        if total_confidence > 300:  # Arbitrary threshold
            validation['warnings'].append("Very high total confidence across diagnoses - review rule weights")
        
        # Check for minimum diagnostic evidence
        total_rules = diagnosis_results.get('total_rules_fired', 0)
        if total_rules < 5:
            validation['warnings'].append("Low number of triggered rules - diagnosis may be incomplete")
        
        return validation
    
    @staticmethod
    def get_follow_up_recommendations(patient_data, diagnosis_results):
        """
        Generate follow-up recommendations based on diagnosis
        
        Args:
            patient_data (dict): Patient information
            diagnosis_results (dict): Diagnosis results
            
        Returns:
            list: Follow-up recommendations
        """
        recommendations = []
        
        primary_diagnosis = diagnosis_results.get('primary_diagnosis', '').lower()
        primary_confidence = diagnosis_results.get('primary_confidence', 0)
        severity = diagnosis_results.get('severity_assessment', 'Minimal')
        
        # Confidence-based recommendations
        if primary_confidence < 50:
            recommendations.append("Schedule comprehensive rheumatological evaluation within 2-4 weeks")
            recommendations.append("Consider additional diagnostic tests: complete blood count, ESR, CRP")
        elif primary_confidence < 70:
            recommendations.append("Follow-up with rheumatologist within 4-6 weeks")
            recommendations.append("Monitor symptom progression with symptom diary")
        else:
            recommendations.append("Initiate appropriate treatment based on confirmed diagnosis")
        
        # Severity-based recommendations
        if severity in ['Moderate', 'Severe']:
            recommendations.append("Consider urgent rheumatology referral")
            recommendations.append("Evaluate need for symptomatic treatment while awaiting specialist consultation")
        
        # Diagnosis-specific recommendations
        if 'rheumatoid' in primary_diagnosis:
            recommendations.append("Laboratory workup: RF, anti-CCP, baseline liver function tests")
            recommendations.append("Consider early DMARD therapy consultation")
            recommendations.append("Screen for extra-articular manifestations")
        elif 'osteoarthritis' in primary_diagnosis:
            recommendations.append("Joint imaging (X-rays) to assess structural changes")
            recommendations.append("Physical therapy evaluation for joint protection strategies")
            recommendations.append("Weight management counseling if applicable")
        elif 'gout' in primary_diagnosis:
            recommendations.append("Serum uric acid measurement")
            recommendations.append("Dietary counseling for purine restriction")
            recommendations.append("Evaluate for metabolic syndrome components")
        elif 'psoriatic' in primary_diagnosis:
            recommendations.append("Dermatology consultation for psoriasis management")
            recommendations.append("Screen for nail changes and enthesitis")
            recommendations.append("Consider imaging of affected joints")
        elif 'ankylosing' in primary_diagnosis:
            recommendations.append("HLA-B27 testing")
            recommendations.append("MRI of sacroiliac joints")
            recommendations.append("Physiotherapy for spinal mobility exercises")
        
        # General recommendations
        recommendations.append("Patient education regarding diagnosed condition")
        recommendations.append("Regular monitoring of treatment response and side effects")
        recommendations.append("Lifestyle modifications: regular exercise, stress management")
        
        return recommendations[:10]  # Limit to top 10 recommendations
