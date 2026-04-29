from typing import Dict, Any, List

class BiomechanicalEngine:
    def __init__(self):
        self.thresholds = {
            'foot_internal_rotation': 15,
            'foot_external_rotation': 15,
            'knee_valgus': 10,
            'knee_varus': 10,
            'pelvic_anterior_tilt': 0.05,
            'pelvic_posterior_tilt': 0.05,
            'rounded_shoulders': 20,
            'forward_head': 30,
            'scapular_asymmetry': 15,
        }

    def analyze(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        results = {
            'detected_conditions': [],
            'chain_effects': [],
            'recommendations': []
        }

        # 1. Foot analysis
        foot_angle = metrics.get('foot_angle', 0)
        if foot_angle > self.thresholds['foot_external_rotation']:
            results['detected_conditions'].append({
                'body_part': 'foot',
                'condition': 'External rotation',
                'severity': 'moderate',
                'details': 'Toes point outward beyond normal range'
            })
        elif foot_angle < -self.thresholds['foot_internal_rotation']:
            results['detected_conditions'].append({
                'body_part': 'foot',
                'condition': 'Internal rotation',
                'severity': 'moderate',
                'details': 'Toes point inward'
            })

        knee_angle = metrics.get('angles', {}).get('left_knee', 180)
        if foot_angle < 0 and knee_angle < 160:
            results['detected_conditions'].append({
                'body_part': 'foot',
                'condition': 'Pronation',
                'severity': 'mild',
                'details': 'Medial arch collapse suspected'
            })

        # 2. Knee analysis
        if knee_angle < 160:
            results['detected_conditions'].append({
                'body_part': 'knee',
                'condition': 'Flexion bias (possible valgus)',
                'severity': 'mild',
                'details': 'Knee bent >20° from straight'
            })

        # 3. Pelvic tilt
        pelvic = metrics.get('pelvic_tilt', ('neutral', 0))
        tilt_type = pelvic[0]
        if tilt_type == 'anterior':
            results['detected_conditions'].append({
                'body_part': 'pelvis',
                'condition': 'Anterior pelvic tilt',
                'severity': 'moderate',
                'details': 'Pelvis rotated forward, increasing lumbar lordosis'
            })
        elif tilt_type == 'posterior':
            results['detected_conditions'].append({
                'body_part': 'pelvis',
                'condition': 'Posterior pelvic tilt',
                'severity': 'moderate',
                'details': 'Pelvis rotated backward, flattening lumbar curve'
            })

        # 4. Spine
        spine_angle = metrics.get('angles', {}).get('spine_angle', 90)
        if spine_angle < 75:
            results['detected_conditions'].append({
                'body_part': 'spine',
                'condition': 'Thoracic kyphosis',
                'severity': 'moderate',
                'details': 'Upper back rounded (spine angle < 75°)'
            })
        elif spine_angle > 105:
            results['detected_conditions'].append({
                'body_part': 'spine',
                'condition': 'Lumbar lordosis',
                'severity': 'moderate',
                'details': 'Excessive lower back curve'
            })

        # 5. Shoulders
        shoulder_level = metrics.get('angles', {}).get('shoulder_level', 0)
        if shoulder_level > 15:
            results['detected_conditions'].append({
                'body_part': 'shoulder',
                'condition': 'Shoulder elevation imbalance',
                'severity': 'mild',
                'details': f'One shoulder {shoulder_level:.1f}px higher'
            })

        alignment = metrics.get('alignment', {})
        if alignment.get('vertical_alignment_percent', 100) < 85:
            results['detected_conditions'].append({
                'body_part': 'shoulder',
                'condition': 'Rounded shoulders',
                'severity': 'moderate',
                'details': 'Shoulders forward relative to hips'
            })

        # 6. Arm rotation
        arm_rot = metrics.get('arm_rotation', 'neutral')
        if arm_rot == 'internal_rotation_dominance':
            results['detected_conditions'].append({
                'body_part': 'rotator_cuff',
                'condition': 'Internal rotation tightness',
                'severity': 'mild',
                'details': 'Arms naturally turn inward'
            })

        # 7. Wrist
        wrist_angle = metrics.get('wrist_flexion', 0)
        if wrist_angle > 20:
            results['detected_conditions'].append({
                'body_part': 'wrist',
                'condition': 'Extension bias',
                'severity': 'mild',
                'details': 'Wrist bent backward'
            })
        elif wrist_angle < -20:
            results['detected_conditions'].append({
                'body_part': 'wrist',
                'condition': 'Flexion bias',
                'severity': 'mild',
                'details': 'Wrist bent forward'
            })

        # 8. Neck
        neck_tilt = metrics.get('neck_tilt', 0)
        if neck_tilt > self.thresholds['forward_head']:
            results['detected_conditions'].append({
                'body_part': 'neck',
                'condition': 'Forward head posture',
                'severity': 'moderate',
                'details': 'Ear forward of shoulder line'
            })

        # 9. Scapular symmetry
        symmetry = metrics.get('symmetry', {})
        scapular_sym = symmetry.get('shoulders', 100)
        if scapular_sym < 85:
            results['detected_conditions'].append({
                'body_part': 'back',
                'condition': 'Scapular imbalance',
                'severity': 'mild',
                'details': 'Left and right scapulae asymmetrical'
            })

        # 10. Chain effects
        chain = []
        foot_cond = next((c for c in results['detected_conditions'] if c['condition'] in ['Pronation', 'Internal rotation']), None)
        knee_cond = next((c for c in results['detected_conditions'] if c['condition'] in ['Flexion bias (possible valgus)']), None)
        pelvic_cond = next((c for c in results['detected_conditions'] if c['condition'] in ['Anterior pelvic tilt']), None)
        if foot_cond and knee_cond:
            chain.append("Foot issue → Knee misalignment → Increased injury risk")
        if pelvic_cond:
            chain.append("Pelvic tilt → Lumbar spine compensation → Low back pain risk")
        results['chain_effects'] = chain

        # Add custom feedback
        results['recommendations'] = self.get_custom_feedback(metrics, results['detected_conditions'])
        return results

    def get_custom_feedback(self, metrics, detected_conditions):
        feedback = []
        for cond in detected_conditions:
            if cond['condition'] == 'Internal rotation' and cond['body_part'] == 'foot':
                feedback.append({
                    'problem': 'Left foot internally rotated',
                    'severity': cond['severity'],
                    'exercises': ['Calf raises', 'Ankle mobility drills', 'Tibialis raises', 'Hip external rotation stretches']
                })
            elif cond['condition'] == 'Forward head posture':
                feedback.append({
                    'problem': 'Forward head posture',
                    'exercises': ['Chin tucks', 'Upper trapezius stretch', 'Deep neck flexor strengthening']
                })
            # Add more rules as needed
        return feedback