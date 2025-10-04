"""
Rule Management and Utilities for Arthritis Expert System
"""

class RuleManager:
    """
    Utility class for managing and analyzing rules
    """
    
    def __init__(self, knowledge_base):
        self.knowledge_base = knowledge_base
    
    def get_rules_by_diagnosis(self, diagnosis):
        """
        Get all rules that can lead to a specific diagnosis
        """
        return [rule for rule in self.knowledge_base.rules 
                if rule['conclusion'] == diagnosis]
    
    def get_rule_statistics(self):
        """
        Generate statistics about the rule base
        """
        stats = {
            'total_rules': len(self.knowledge_base.rules),
            'rules_by_diagnosis': {},
            'average_weight': 0,
            'weight_distribution': {},
            'rule_complexity': {}
        }
        
        # Count rules by diagnosis
        for rule in self.knowledge_base.rules:
            diagnosis = rule['conclusion']
            stats['rules_by_diagnosis'][diagnosis] = stats['rules_by_diagnosis'].get(diagnosis, 0) + 1
        
        # Calculate average weight
        total_weight = sum(rule['weight'] for rule in self.knowledge_base.rules)
        stats['average_weight'] = total_weight / len(self.knowledge_base.rules)
        
        # Weight distribution
        for rule in self.knowledge_base.rules:
            weight_range = self._get_weight_range(rule['weight'])
            stats['weight_distribution'][weight_range] = stats['weight_distribution'].get(weight_range, 0) + 1
        
        return stats
    
    def _get_weight_range(self, weight):
        """Categorize weight into ranges"""
        if weight >= 0.8:
            return 'Very High (0.8-1.0)'
        elif weight >= 0.6:
            return 'High (0.6-0.8)'
        elif weight >= 0.4:
            return 'Medium (0.4-0.6)'
        elif weight >= 0.2:
            return 'Low (0.2-0.4)'
        else:
            return 'Very Low (0.0-0.2)'
    
    def validate_rules(self):
        """
        Validate rule structure and consistency
        """
        validation_results = {
            'valid_rules': [],
            'invalid_rules': [],
            'warnings': []
        }
        
        required_fields = ['id', 'name', 'condition', 'conclusion', 'weight']
        
        for rule in self.knowledge_base.rules:
            rule_valid = True
            rule_issues = []
            
            # Check required fields
            for field in required_fields:
                if field not in rule:
                    rule_issues.append(f"Missing field: {field}")
                    rule_valid = False
            
            # Check weight range
            if 'weight' in rule:
                weight = rule['weight']
                if not isinstance(weight, (int, float)) or not 0 <= weight <= 1:
                    rule_issues.append("Weight must be a number between 0 and 1")
                    rule_valid = False
            
            # Check if condition is callable
            if 'condition' in rule and not callable(rule['condition']):
                rule_issues.append("Condition must be a callable function")
                rule_valid = False
            
            if rule_valid:
                validation_results['valid_rules'].append(rule['id'])
            else:
                validation_results['invalid_rules'].append({
                    'rule_id': rule.get('id', 'Unknown'),
                    'issues': rule_issues
                })
        
        return validation_results
    
    def find_conflicting_rules(self):
        """
        Find rules that might conflict with each other
        """
        conflicts = []
        
        # Group rules by conclusion
        rules_by_conclusion = {}
        for rule in self.knowledge_base.rules:
            conclusion = rule['conclusion']
            if conclusion not in rules_by_conclusion:
                rules_by_conclusion[conclusion] = []
            rules_by_conclusion[conclusion].append(rule)
        
        # Look for mutually exclusive diagnoses with high weights
        exclusive_pairs = [
            ('rheumatoid_arthritis', 'osteoarthritis'),
            ('gout', 'rheumatoid_arthritis'),
            ('mechanical_arthritis', 'inflammatory_arthritis')
        ]
        
        for diagnosis1, diagnosis2 in exclusive_pairs:
            if diagnosis1 in rules_by_conclusion and diagnosis2 in rules_by_conclusion:
                high_weight_rules1 = [r for r in rules_by_conclusion[diagnosis1] if r['weight'] >= 0.7]
                high_weight_rules2 = [r for r in rules_by_conclusion[diagnosis2] if r['weight'] >= 0.7]
                
                if high_weight_rules1 and high_weight_rules2:
                    conflicts.append({
                        'type': 'mutually_exclusive',
                        'diagnoses': [diagnosis1, diagnosis2],
                        'rules': [r['id'] for r in high_weight_rules1 + high_weight_rules2]
                    })
        
        return conflicts
    
    def get_rule_coverage(self, patient_facts):
        """
        Analyze which rules would be triggered by given patient facts
        """
        triggered_rules = []
        untriggered_rules = []
        
        for rule in self.knowledge_base.rules:
            try:
                if rule['condition'](patient_facts):
                    triggered_rules.append({
                        'id': rule['id'],
                        'name': rule['name'],
                        'conclusion': rule['conclusion'],
                        'weight': rule['weight']
                    })
                else:
                    untriggered_rules.append(rule['id'])
            except Exception as e:
                untriggered_rules.append(rule['id'])
        
        return {
            'triggered_rules': triggered_rules,
            'untriggered_rules': untriggered_rules,
            'coverage_percentage': len(triggered_rules) / len(self.knowledge_base.rules) * 100
        }
    
    def suggest_additional_rules(self, diagnosis_results):
        """
        Suggest additional rules that might be needed based on diagnosis results
        """
        suggestions = []
        
        # Check for diagnoses with low confidence
        low_confidence_diagnoses = [
            d for d in diagnosis_results.get('all_diagnoses', []) 
            if d['confidence'] < 60
        ]
        
        for diagnosis in low_confidence_diagnoses:
            diagnosis_name = diagnosis['diagnosis']
            suggestions.append(
                f"Consider adding more specific rules for {diagnosis_name} "
                f"to improve diagnostic confidence (currently {diagnosis['confidence']}%)"
            )
        
        # Check for rule coverage
        total_rules = diagnosis_results.get('total_rules_fired', 0)
        if total_rules < 10:
            suggestions.append(
                "Low rule activation suggests need for more general screening rules"
            )
        
        return suggestions
    
    def generate_rule_documentation(self):
        """
        Generate documentation for all rules
        """
        documentation = {
            'overview': {
                'total_rules': len(self.knowledge_base.rules),
                'diagnoses_covered': len(set(rule['conclusion'] for rule in self.knowledge_base.rules)),
                'average_weight': sum(rule['weight'] for rule in self.knowledge_base.rules) / len(self.knowledge_base.rules)
            },
            'rules_by_diagnosis': {},
            'high_weight_rules': [],
            'diagnostic_pathways': {}
        }
        
        # Group rules by diagnosis
        for rule in self.knowledge_base.rules:
            diagnosis = rule['conclusion']
            if diagnosis not in documentation['rules_by_diagnosis']:
                documentation['rules_by_diagnosis'][diagnosis] = []
            
            documentation['rules_by_diagnosis'][diagnosis].append({
                'id': rule['id'],
                'name': rule['name'],
                'weight': rule['weight'],
                'explanation': rule.get('explanation', 'No explanation provided')
            })
        
        # Identify high-weight rules
        documentation['high_weight_rules'] = [
            {
                'id': rule['id'],
                'name': rule['name'],
                'conclusion': rule['conclusion'],
                'weight': rule['weight'],
                'explanation': rule.get('explanation', 'No explanation provided')
            }
            for rule in self.knowledge_base.rules
            if rule['weight'] >= 0.8
        ]
        
        return documentation

class RuleOptimizer:
    """
    Utility class for optimizing rule performance
    """
    
    def __init__(self, knowledge_base):
        self.knowledge_base = knowledge_base
    
    def optimize_rule_weights(self, training_cases):
        """
        Optimize rule weights based on training cases
        Note: This is a simplified optimization - could be expanded with ML techniques
        """
        weight_adjustments = {}
        
        for case in training_cases:
            patient_facts = case['facts']
            expected_diagnosis = case['diagnosis']
            
            # Find rules that should fire for this diagnosis
            relevant_rules = [
                rule for rule in self.knowledge_base.rules
                if rule['conclusion'] == expected_diagnosis
            ]
            
            # Check which rules actually fire
            firing_rules = []
            for rule in relevant_rules:
                try:
                    if rule['condition'](patient_facts):
                        firing_rules.append(rule)
                except:
                    pass
            
            # Suggest weight adjustments
            if len(firing_rules) < len(relevant_rules) * 0.5:  # Less than 50% firing
                # Suggest increasing weights for firing rules
                for rule in firing_rules:
                    if rule['id'] not in weight_adjustments:
                        weight_adjustments[rule['id']] = []
                    weight_adjustments[rule['id']].append('increase')
        
        return weight_adjustments
    
    def identify_redundant_rules(self):
        """
        Identify potentially redundant rules
        """
        redundant_candidates = []
        
        # Group rules by conclusion
        rules_by_conclusion = {}
        for rule in self.knowledge_base.rules:
            conclusion = rule['conclusion']
            if conclusion not in rules_by_conclusion:
                rules_by_conclusion[conclusion] = []
            rules_by_conclusion[conclusion].append(rule)
        
        # Look for rules with very similar weights and same conclusion
        for conclusion, rules in rules_by_conclusion.items():
            if len(rules) > 1:
                for i, rule1 in enumerate(rules):
                    for rule2 in rules[i+1:]:
                        weight_diff = abs(rule1['weight'] - rule2['weight'])
                        if weight_diff < 0.1:  # Very similar weights
                            redundant_candidates.append({
                                'rule1': rule1['id'],
                                'rule2': rule2['id'],
                                'conclusion': conclusion,
                                'weight_similarity': 1 - weight_diff
                            })
        
        return redundant_candidates
