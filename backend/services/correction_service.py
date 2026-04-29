"""
Correction Service
Provides personalized corrections and improvement plans
"""

from typing import Dict, Any, List


class CorrectionService:
    """Provides correction and improvement recommendations"""

    def __init__(self):
        """Initialize the service"""
        self.exercise_library = self._build_exercise_library()
        self.ergonomic_tips = self._build_ergonomic_tips()

    def get_corrections(self, posture_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get corrections for posture issues
        
        Args:
            posture_data: Output from PostureAnalyzer.analyze()
            
        Returns:
            Dictionary with corrections and exercises
        """
        corrections = {
            'immediate_fixes': [],
            'exercises': [],
            'ergonomic_changes': [],
            'daily_habits': [],
            'progression_plan': None
        }

        if not posture_data.get('success'):
            return corrections

        metrics = posture_data.get('metrics', {})
        
        # Get immediate fixes based on deviations
        corrections['immediate_fixes'] = self._get_immediate_fixes(metrics)
        
        # Get recommended exercises
        corrections['exercises'] = self._get_exercises(metrics)
        
        # Get ergonomic recommendations
        corrections['ergonomic_changes'] = self._get_ergonomic_changes(metrics)
        
        # Get daily habit recommendations
        corrections['daily_habits'] = self._get_daily_habits(metrics)
        
        # Create progression plan
        corrections['progression_plan'] = self._create_progression_plan(metrics)

        return corrections

    def get_metric_recommendations(self, metrics_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get recommendations based on body metrics
        
        Args:
            metrics_data: Output from BodyMetricsCalculator.calculate()
            
        Returns:
            Dictionary with recommendations
        """
        recommendations = {
            'nutrition': [],
            'exercise': [],
            'lifestyle': [],
            'monitoring': []
        }

        if not metrics_data:
            return recommendations

        calculated = metrics_data.get('calculated', {})

        # Nutrition recommendations
        bmi = calculated.get('bmi', {}).get('value', 25)
        if bmi > 25:
            recommendations['nutrition'].extend([
                {
                    'priority': 'High',
                    'action': 'Create caloric deficit',
                    'details': 'Aim for 500 kcal deficit daily for ~0.5kg/week weight loss'
                },
                {
                    'priority': 'High',
                    'action': 'Increase protein intake',
                    'details': '1.6-2.2g per kg body weight to preserve muscle mass'
                },
                {
                    'priority': 'Medium',
                    'action': 'Reduce processed foods',
                    'details': 'Focus on whole grains, vegetables, lean proteins'
                }
            ])

        # Exercise recommendations
        body_fat = calculated.get('body_fat', {}).get('percentage', 25)
        if body_fat > 25:
            recommendations['exercise'].extend([
                {
                    'type': 'Cardiovascular',
                    'frequency': '4-5 times/week',
                    'duration': '30-45 minutes',
                    'intensity': 'Moderate (60-70% max heart rate)'
                },
                {
                    'type': 'Resistance Training',
                    'frequency': '2-3 times/week',
                    'duration': '45-60 minutes',
                    'focus': 'Full body compound movements'
                },
                {
                    'type': 'HIIT Training',
                    'frequency': '1-2 times/week',
                    'duration': '20-30 minutes',
                    'benefit': 'Efficient fat burning and metabolic boost'
                }
            ])

        return recommendations

    def create_improvement_plan(self, posture_data: Dict[str, Any], 
                               metrics_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create comprehensive improvement plan combining posture and metrics
        
        Args:
            posture_data: Posture analysis output
            metrics_data: Body metrics output
            
        Returns:
            Detailed improvement plan
        """
        plan = {
            'duration_weeks': 12,
            'phases': [],
            'expected_outcomes': [],
            'success_metrics': []
        }

        # Phase 1: Foundation (Weeks 1-4)
        plan['phases'].append({
            'name': 'Foundation Phase',
            'weeks': '1-4',
            'focus': 'Build awareness and establish baseline habits',
            'daily_actions': [
                'Take posture inventory every morning',
                'Perform 2 corrective exercises (10-15 mins)',
                'Set 3 hourly posture checks',
                'Practice basic stretching routine (5-10 mins)'
            ],
            'weekly_milestones': [
                'Week 1: Establish routine consistency',
                'Week 2: Identify trigger positions',
                'Week 3: Notice gradual improvements',
                'Week 4: Increase exercise intensity'
            ]
        })

        # Phase 2: Development (Weeks 5-8)
        plan['phases'].append({
            'name': 'Development Phase',
            'weeks': '5-8',
            'focus': 'Build strength and address major deviations',
            'daily_actions': [
                'Perform 4 corrective exercises (20-30 mins)',
                'Maintain posture checks (hourly)',
                'Strength training 3x per week',
                'Daily stretching and mobility work (15 mins)'
            ],
            'weekly_milestones': [
                'Week 5: Noticeable posture improvement',
                'Week 6: Increased exercise difficulty',
                'Week 7: Better posture awareness throughout day',
                'Week 8: Demonstrate strength gains'
            ]
        })

        # Phase 3: Integration (Weeks 9-12)
        plan['phases'].append({
            'name': 'Integration Phase',
            'weeks': '9-12',
            'focus': 'Solidify new habits and prevent regression',
            'daily_actions': [
                'Maintain advanced exercise routine',
                'Periodic posture checks (every 2-3 hours)',
                'Strength training 2-3x per week',
                'Advanced mobility work'
            ],
            'weekly_milestones': [
                'Week 9: Posture becomes second nature',
                'Week 10: Significant strength improvements',
                'Week 11: Eliminate compensatory patterns',
                'Week 12: Establish long-term habits'
            ]
        })

        # Expected outcomes
        plan['expected_outcomes'] = [
            'Improved posture alignment (30-40% increase)',
            'Reduced pain and discomfort',
            'Enhanced body awareness',
            'Increased strength in stabilizer muscles',
            'Better movement quality',
            'Improved confidence and presence'
        ]

        # Success metrics
        plan['success_metrics'] = [
            {'metric': 'Alignment Score', 'baseline': 0, 'target': 80, 'unit': 'points'},
            {'metric': 'Pain Level', 'baseline': 0, 'target': 0, 'unit': 'out of 10'},
            {'metric': 'Posture Awareness', 'baseline': 'Low', 'target': 'High', 'unit': 'level'},
            {'metric': 'Exercise Consistency', 'baseline': 0, 'target': 90, 'unit': 'percent'},
            {'metric': 'Mobility Improvement', 'baseline': 0, 'target': 25, 'unit': 'percent'}
        ]

        return plan

    def _get_immediate_fixes(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get immediate fixes that can be applied now"""
        fixes = []

        alignment = metrics.get('alignment', {})
        head_offset = alignment.get('head_offset_percent', 0)

        if head_offset > 10:
            fixes.append({
                'issue': 'Forward Head Posture',
                'immediate_action': 'Retract chin and align head over shoulders',
                'duration': 'Every hour, hold for 30 seconds',
                'technique': [
                    '1. Gently pull your chin back',
                    '2. Keep eyes forward',
                    '3. Feel the stretch in neck',
                    '4. Hold for 30 seconds',
                    '5. Relax and repeat 3x'
                ]
            })

        angles = metrics.get('angles', {})
        shoulder_level = angles.get('shoulder_level', 0)

        if shoulder_level > 10:
            fixes.append({
                'issue': 'Uneven Shoulders',
                'immediate_action': 'Roll shoulders back and level them',
                'duration': 'Every 30 minutes, 10 repetitions',
                'technique': [
                    '1. Lift both shoulders to ears',
                    '2. Roll them back',
                    '3. Drop them down',
                    '4. Check they are level',
                    '5. Repeat 10 times'
                ]
            })

        spine_angle = angles.get('spine_angle', 90)
        if abs(spine_angle - 90) > 15:
            fixes.append({
                'issue': 'Spinal Misalignment',
                'immediate_action': 'Sit/stand with neutral spine',
                'duration': 'Maintain throughout day',
                'technique': [
                    '1. Sit with back against chair',
                    '2. Maintain natural curves',
                    '3. Engage core gently',
                    '4. Relax shoulders down',
                    '5. Keep head neutral'
                ]
            })

        return fixes

    def _get_exercises(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get recommended exercises"""
        exercises = []

        angles = metrics.get('angles', {})
        alignment = metrics.get('alignment', {})
        symmetry = metrics.get('symmetry', {})

        # Forward head posture exercises
        if alignment.get('head_offset_percent', 0) > 10:
            exercises.extend([
                {
                    'name': 'Chin Tucks',
                    'difficulty': 'Beginner',
                    'duration': '3 sets x 15 reps',
                    'frequency': 'Daily',
                    'description': 'Strengthen deep neck flexors',
                    'instructions': [
                        'Sit or stand upright',
                        'Gently pull chin straight back',
                        'Hold 2-3 seconds',
                        'Return to start',
                        'Keep eyes forward throughout'
                    ],
                    'benefits': 'Corrects forward head posture'
                },
                {
                    'name': 'Neck Retractions',
                    'difficulty': 'Beginner',
                    'duration': '3 sets x 12 reps',
                    'frequency': 'Daily',
                    'description': 'Mobilize cervical spine',
                    'instructions': [
                        'Sit upright with good posture',
                        'Slowly retract neck backward',
                        'Feel gentle stretch in front of neck',
                        'Hold for 2 seconds',
                        'Return slowly'
                    ],
                    'benefits': 'Improves neck alignment'
                }
            ])

        # Shoulder exercises
        if angles.get('shoulder_level', 0) > 10 or symmetry.get('shoulders', 100) < 90:
            exercises.extend([
                {
                    'name': 'Band Pull-Aparts',
                    'difficulty': 'Beginner',
                    'duration': '3 sets x 15 reps',
                    'frequency': '3x per week',
                    'description': 'Strengthen scapular muscles',
                    'instructions': [
                        'Hold resistance band with arms extended',
                        'Pull band apart by moving arms to sides',
                        'Squeeze shoulder blades together',
                        'Control return to center',
                        'Keep arms at shoulder height'
                    ],
                    'benefits': 'Improves shoulder alignment'
                },
                {
                    'name': 'Reverse Pec Flyes',
                    'difficulty': 'Intermediate',
                    'duration': '3 sets x 12 reps',
                    'frequency': '3x per week',
                    'description': 'Strengthen rear deltoids',
                    'instructions': [
                        'Sit with slight forward lean',
                        'Raise arms to sides with light dumbbells',
                        'Squeeze shoulder blades together',
                        'Lower with control',
                        'Keep slight bend in elbows'
                    ],
                    'benefits': 'Balances shoulder musculature'
                }
            ])

        # Core exercises
        if abs(angles.get('spine_angle', 90) - 90) > 15:
            exercises.extend([
                {
                    'name': 'Dead Bug',
                    'difficulty': 'Beginner',
                    'duration': '3 sets x 10 reps per side',
                    'frequency': 'Daily',
                    'description': 'Strengthen deep core muscles',
                    'instructions': [
                        'Lie on back with arms up, knees bent 90°',
                        'Extend right arm and left leg',
                        'Keep lower back neutral',
                        'Return to start',
                        'Alternate sides'
                    ],
                    'benefits': 'Improves spinal stability'
                },
                {
                    'name': 'Bird Dogs',
                    'difficulty': 'Intermediate',
                    'duration': '3 sets x 10 reps per side',
                    'frequency': '4x per week',
                    'description': 'Enhance core stability',
                    'instructions': [
                        'Start on hands and knees',
                        'Extend right arm forward, left leg back',
                        'Maintain neutral spine',
                        'Hold 2 seconds',
                        'Return and alternate'
                    ],
                    'benefits': 'Builds postural stability'
                }
            ])

        return exercises

    def _get_ergonomic_changes(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get ergonomic recommendations"""
        return [
            {
                'location': 'Workspace',
                'changes': [
                    {
                        'item': 'Monitor Height',
                        'current': 'Likely too low',
                        'fix': 'Top of monitor at eye level',
                        'impact': 'Reduces forward head posture'
                    },
                    {
                        'item': 'Chair Support',
                        'current': 'Assess current setup',
                        'fix': 'Use ergonomic chair with lumbar support',
                        'impact': 'Supports natural spine curvature'
                    },
                    {
                        'item': 'Desk Height',
                        'current': 'Likely too high or low',
                        'fix': 'Elbows at 90° when seated',
                        'impact': 'Reduces shoulder strain'
                    },
                    {
                        'item': 'Keyboard/Mouse',
                        'current': 'Likely not optimally positioned',
                        'fix': 'Use keyboard tray at elbow height',
                        'impact': 'Reduces wrist and neck strain'
                    }
                ]
            },
            {
                'location': 'Sleep',
                'changes': [
                    {
                        'item': 'Pillow Height',
                        'current': 'Check current setup',
                        'fix': 'Neutral neck alignment (not too high/low)',
                        'impact': 'Prevents overnight posture strain'
                    },
                    {
                        'item': 'Sleep Position',
                        'current': 'Assess preferred position',
                        'fix': 'Side or back sleeping preferred',
                        'impact': 'Reduces spinal stress'
                    },
                    {
                        'item': 'Mattress Support',
                        'current': 'Check firmness level',
                        'fix': 'Medium-firm mattress with good support',
                        'impact': 'Maintains spinal alignment'
                    }
                ]
            }
        ]

    def _get_daily_habits(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get daily habit recommendations"""
        return [
            {
                'time': 'Morning (upon waking)',
                'habits': [
                    'Perform 5-minute stretching routine',
                    'Do posture assessment',
                    'Set intention for good posture throughout day'
                ]
            },
            {
                'time': 'Throughout day',
                'habits': [
                    'Hourly posture checks',
                    'Movement breaks every 30 minutes',
                    'Stay hydrated',
                    'Practice diaphragmatic breathing'
                ]
            },
            {
                'time': 'Lunch break',
                'habits': [
                    'Take 10-minute walk',
                    'Perform quick stretching (5 mins)',
                    'Posture reset exercises'
                ]
            },
            {
                'time': 'Evening',
                'habits': [
                    'Foam rolling (10 minutes)',
                    'Stretching routine (10 minutes)',
                    'Reflect on posture during day',
                    'Prepare for good sleep posture'
                ]
            }
        ]

    def _create_progression_plan(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Create exercise progression plan"""
        return {
            'week_1_2': {
                'focus': 'Learn correct form',
                'intensity': 'Light',
                'frequency': '4-5 days/week',
                'duration_per_session': '15-20 minutes',
                'exercises_per_session': 4,
                'sets_and_reps': '2-3 sets x 12-15 reps'
            },
            'week_3_4': {
                'focus': 'Build endurance',
                'intensity': 'Light to Moderate',
                'frequency': '5-6 days/week',
                'duration_per_session': '20-30 minutes',
                'exercises_per_session': 5,
                'sets_and_reps': '3 sets x 12-15 reps'
            },
            'week_5_8': {
                'focus': 'Increase strength',
                'intensity': 'Moderate',
                'frequency': '5-6 days/week',
                'duration_per_session': '30-45 minutes',
                'exercises_per_session': 6,
                'sets_and_reps': '3-4 sets x 8-12 reps'
            },
            'week_9_12': {
                'focus': 'Advanced training',
                'intensity': 'Moderate to High',
                'frequency': '5-6 days/week',
                'duration_per_session': '45-60 minutes',
                'exercises_per_session': 7,
                'sets_and_reps': '4 sets x 6-10 reps'
            }
        }

    def _build_exercise_library(self) -> Dict[str, Any]:
        """Build exercise reference library"""
        return {
            'neck': ['Chin Tucks', 'Neck Retractions'],
            'shoulders': ['Band Pull-Aparts', 'Reverse Pec Flyes'],
            'core': ['Dead Bug', 'Bird Dogs'],
            'back': ['Rows', 'Lat Pulldowns'],
            'stretching': ['Chest Stretch', 'Neck Stretch', 'Cat-Cow']
        }

    def _build_ergonomic_tips(self) -> Dict[str, Any]:
        """Build ergonomic tips library"""
        return {
            'sitting': [
                'Keep feet flat on floor',
                'Maintain 90-90-90 position',
                'Support natural spine curves'
            ],
            'standing': [
                'Distribute weight evenly',
                'Keep shoulders relaxed',
                'Engage core lightly'
            ]
        }


# Export for use in app
if __name__ == '__main__':
    service = CorrectionService()
    print("CorrectionService initialized successfully")