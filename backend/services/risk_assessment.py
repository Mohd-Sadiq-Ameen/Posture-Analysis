"""
Risk Assessment Service
Evaluates health risks from posture and body metrics
"""

from typing import Dict, Any, List


class RiskAssessmentService:
    """Assesses health risks from analysis data"""

    def __init__(self):
        """Initialize the service"""
        self.risk_levels = ['Low', 'Mild', 'Moderate', 'High', 'Severe']

    def assess_risks(self, posture_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Assess health risks from posture analysis
        
        Args:
            posture_data: Output from PostureAnalyzer.analyze()
            
        Returns:
            Dictionary with risk assessment
        """
        risks = {
            'posture_risks': [],
            'overall_risk_score': 0,
            'priority_areas': []
        }

        if not posture_data.get('success'):
            return risks

        deviations = posture_data.get('metrics', {}).get('alignment', {})
        metrics = posture_data.get('metrics', {})

        # Assess each type of risk
        risks['posture_risks'].extend(self._assess_spinal_risk(metrics))
        risks['posture_risks'].extend(self._assess_muscular_risk(metrics))
        risks['posture_risks'].extend(self._assess_neurological_risk(metrics))
        risks['posture_risks'].extend(self._assess_joint_risk(metrics))

        # Calculate overall risk score
        if risks['posture_risks']:
            risk_weights = {
                'severe': 5,
                'high': 4,
                'moderate': 3,
                'mild': 2,
                'low': 1
            }
            
            total_weight = sum(
                risk_weights.get(r.get('severity', 'mild').lower(), 2)
                for r in risks['posture_risks']
            )
            
            risks['overall_risk_score'] = min(total_weight * 10, 100)

        # Identify priority areas
        risks['priority_areas'] = self._identify_priority_areas(risks['posture_risks'])

        return risks

    def assess_body_metrics(self, metrics_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Assess health risks from body metrics
        
        Args:
            metrics_data: Output from BodyMetricsCalculator.calculate()
            
        Returns:
            Dictionary with risk assessment
        """
        risks = {
            'metric_risks': [],
            'risk_categories': {},
            'intervention_needed': False
        }

        if not metrics_data:
            return risks

        calculated = metrics_data.get('calculated', {})

        # BMI Risk
        bmi_data = calculated.get('bmi', {})
        bmi_risk = self._assess_bmi_risk(bmi_data)
        if bmi_risk:
            risks['metric_risks'].append(bmi_risk)
            risks['risk_categories']['weight'] = bmi_risk['severity']

        # WHR Risk
        whr_data = calculated.get('whr', {})
        whr_risk = self._assess_whr_risk(whr_data)
        if whr_risk:
            risks['metric_risks'].append(whr_risk)
            risks['risk_categories']['visceral_fat'] = whr_risk['severity']

        # Body Fat Risk
        body_fat_data = calculated.get('body_fat', {})
        body_fat_risk = self._assess_body_fat_risk(body_fat_data)
        if body_fat_risk:
            risks['metric_risks'].append(body_fat_risk)
            risks['risk_categories']['body_composition'] = body_fat_risk['severity']

        # Determine if intervention needed
        risks['intervention_needed'] = any(
            r.get('severity') in ['Moderate', 'High', 'Severe']
            for r in risks['metric_risks']
        )

        return risks

    def assess_combined(self, posture_data: Dict[str, Any], 
                       metrics_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Assess combined risks from posture and metrics
        
        Args:
            posture_data: Posture analysis output
            metrics_data: Body metrics output
            
        Returns:
            Dictionary with combined risk assessment
        """
        combined_risks = {
            'posture_risks': self.assess_risks(posture_data),
            'metric_risks': self.assess_body_metrics(metrics_data),
            'interaction_risks': [],
            'total_risk_score': 0,
            'risk_profile': ''
        }

        # Assess interaction risks
        if posture_data.get('success') and metrics_data:
            combined_risks['interaction_risks'] = self._assess_interaction_risks(
                posture_data, metrics_data
            )

        # Calculate total risk score
        posture_score = combined_risks['posture_risks'].get('overall_risk_score', 0)
        
        metric_score = 0
        if combined_risks['metric_risks'].get('metric_risks'):
            risk_weights = {'Severe': 100, 'High': 75, 'Moderate': 50, 'Mild': 25, 'Low': 0}
            for risk in combined_risks['metric_risks']['metric_risks']:
                metric_score = max(metric_score, risk_weights.get(risk.get('severity', 'Low'), 0))

        combined_risks['total_risk_score'] = (posture_score * 0.5 + metric_score * 0.5)

        # Determine risk profile
        score = combined_risks['total_risk_score']
        if score >= 75:
            combined_risks['risk_profile'] = 'High Risk - Urgent intervention recommended'
        elif score >= 50:
            combined_risks['risk_profile'] = 'Moderate Risk - Professional consultation recommended'
        elif score >= 25:
            combined_risks['risk_profile'] = 'Mild Risk - Preventive measures recommended'
        else:
            combined_risks['risk_profile'] = 'Low Risk - Continue healthy habits'

        return combined_risks

    def _assess_spinal_risk(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Assess spinal health risks"""
        risks = []
        angles = metrics.get('angles', {})

        spine_angle = angles.get('spine_angle', 90)
        
        if abs(spine_angle - 90) > 20:
            risks.append({
                'type': 'Severe Spinal Misalignment',
                'severity': 'High',
                'description': 'Significant deviation from neutral spine',
                'consequences': [
                    'Herniated disc risk',
                    'Chronic lower back pain',
                    'Nerve compression',
                    'Degenerative disc disease'
                ],
                'timeline': 'Months to years'
            })
        elif abs(spine_angle - 90) > 10:
            risks.append({
                'type': 'Spinal Misalignment',
                'severity': 'Moderate',
                'description': 'Minor spinal deviation detected',
                'consequences': [
                    'Back pain and discomfort',
                    'Muscle tension',
                    'Reduced mobility'
                ],
                'timeline': 'Weeks to months'
            })

        # Forward head posture
        alignment = metrics.get('alignment', {})
        head_offset = alignment.get('head_offset_percent', 0)
        
        if head_offset > 15:
            risks.append({
                'type': 'Forward Head Posture',
                'severity': 'Moderate',
                'description': 'Head positioned significantly forward',
                'consequences': [
                    'Neck pain and stiffness',
                    'Tension headaches',
                    'TMJ disorder risk',
                    'Increased neck strain'
                ],
                'timeline': 'Weeks to months'
            })

        return risks

    def _assess_muscular_risk(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Assess muscular imbalance risks"""
        risks = []
        symmetry = metrics.get('symmetry', {})

        overall_symmetry = symmetry.get('overall', 100)

        if overall_symmetry < 75:
            risks.append({
                'type': 'Severe Muscle Imbalance',
                'severity': 'High',
                'description': 'Significant asymmetry detected',
                'consequences': [
                    'Uneven muscle development',
                    'Increased injury risk',
                    'Movement dysfunction',
                    'Chronic pain patterns'
                ],
                'timeline': 'Months'
            })
        elif overall_symmetry < 85:
            risks.append({
                'type': 'Moderate Muscle Imbalance',
                'severity': 'Moderate',
                'description': 'Some asymmetry in body alignment',
                'consequences': [
                    'Muscle tension on stronger side',
                    'Weakness on weaker side',
                    'Movement dysfunction'
                ],
                'timeline': 'Weeks to months'
            })

        return risks

    def _assess_neurological_risk(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Assess neurological risks"""
        risks = []
        angles = metrics.get('angles', {})

        # Nerve compression risk from spine angle
        spine_angle = angles.get('spine_angle', 90)
        
        if abs(spine_angle - 90) > 20:
            risks.append({
                'type': 'Nerve Compression Risk',
                'severity': 'Moderate',
                'description': 'Spinal deviation may compress nerves',
                'consequences': [
                    'Radiating pain',
                    'Numbness or tingling',
                    'Weakness in limbs'
                ],
                'timeline': 'Variable'
            })

        return risks

    def _assess_joint_risk(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Assess joint stress risks"""
        risks = []
        angles = metrics.get('angles', {})

        left_knee = angles.get('left_knee', 180)
        right_knee = angles.get('right_knee', 180)

        if left_knee < 160 or right_knee < 160:
            risks.append({
                'type': 'Knee Joint Stress',
                'severity': 'Moderate',
                'description': 'Knees may be experiencing excessive stress',
                'consequences': [
                    'Knee pain',
                    'Accelerated cartilage wear',
                    'Arthritis risk'
                ],
                'timeline': 'Months to years'
            })

        return risks

    def _assess_bmi_risk(self, bmi_data: Dict[str, Any]) -> Dict[str, Any]:
        """Assess BMI-related risks"""
        category = bmi_data.get('category', '')
        value = bmi_data.get('value', 25)

        if value >= 35:
            return {
                'type': 'Obesity',
                'severity': 'High',
                'category': 'BMI',
                'value': value,
                'risks': [
                    'Type 2 Diabetes',
                    'Heart Disease',
                    'Hypertension',
                    'Joint problems'
                ]
            }
        elif value >= 30:
            return {
                'type': 'Overweight',
                'severity': 'Moderate',
                'category': 'BMI',
                'value': value,
                'risks': [
                    'Increased cardiovascular risk',
                    'Metabolic syndrome',
                    'Type 2 Diabetes'
                ]
            }
        elif value < 18.5:
            return {
                'type': 'Underweight',
                'severity': 'Mild',
                'category': 'BMI',
                'value': value,
                'risks': [
                    'Nutritional deficiency',
                    'Weak immune system',
                    'Bone density issues'
                ]
            }

        return None

    def _assess_whr_risk(self, whr_data: Dict[str, Any]) -> Dict[str, Any]:
        """Assess Waist-to-Hip Ratio risks"""
        category = whr_data.get('category', '')
        value = whr_data.get('value', 0)

        if category == 'High Risk':
            return {
                'type': 'High Visceral Fat',
                'severity': 'Moderate',
                'category': 'Waist-to-Hip Ratio',
                'value': value,
                'risks': [
                    'Metabolic syndrome',
                    'Cardiovascular disease',
                    'Type 2 Diabetes'
                ]
            }
        elif category == 'Moderate Risk':
            return {
                'type': 'Moderate Visceral Fat',
                'severity': 'Mild',
                'category': 'Waist-to-Hip Ratio',
                'value': value,
                'risks': [
                    'Monitor health metrics',
                    'Increase physical activity'
                ]
            }

        return None

    def _assess_body_fat_risk(self, body_fat_data: Dict[str, Any]) -> Dict[str, Any]:
        """Assess body fat percentage risks"""
        category = body_fat_data.get('category', '')
        percentage = body_fat_data.get('percentage', 0)

        if category == 'Obese':
            return {
                'type': 'High Body Fat',
                'severity': 'High',
                'category': 'Body Composition',
                'value': percentage,
                'risks': [
                    'Metabolic dysfunction',
                    'Cardiovascular strain',
                    'Reduced life expectancy'
                ]
            }
        elif category == 'Fitness' or category == 'Athletic':
            return None

        return None

    def _assess_interaction_risks(self, posture_data: Dict[str, Any], 
                                 metrics_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Assess interaction between posture and body metrics"""
        interaction_risks = []

        # If overweight + poor posture = higher back pain risk
        bmi_value = metrics_data.get('calculated', {}).get('bmi', {}).get('value', 25)
        posture_score = posture_data.get('metrics', {}).get('alignment', {}).get('overall_alignment_score', 100)

        if bmi_value > 28 and posture_score < 70:
            interaction_risks.append({
                'type': 'Compounded Joint Stress',
                'severity': 'High',
                'description': 'Poor posture combined with excess weight creates high stress',
                'recommendation': 'Immediate posture improvement + gradual weight reduction'
            })

        return interaction_risks

    def _identify_priority_areas(self, risks: List[Dict[str, Any]]) -> List[str]:
        """Identify priority areas for intervention"""
        priority = []
        
        severity_order = {'Severe': 0, 'High': 1, 'Moderate': 2, 'Mild': 3}
        
        # Sort by severity
        sorted_risks = sorted(
            risks,
            key=lambda x: severity_order.get(x.get('severity', 'Mild'), 4)
        )

        # Get top 3 priority areas
        for risk in sorted_risks[:3]:
            priority.append(f"{risk.get('type', '')} (Priority: {risk.get('severity', '')})")

        return priority


# Export for use in app
if __name__ == '__main__':
    service = RiskAssessmentService()
    print("RiskAssessmentService initialized successfully")