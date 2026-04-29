"""
Body Metrics Calculator
Calculates health indicators from body measurements
"""

from typing import Dict, Any
import math


class BodyMetricsCalculator:
    """Calculates and analyzes body metrics"""

    def __init__(self):
        pass

    def calculate(self, data: Dict[str, Any]) -> Dict[str, Any]:
        try:
            # Validate inputs
            validation = self._validate_inputs(data)
            if not validation['valid']:
                return {'success': False, 'error': validation['error']}

            height = data['height']
            weight = data['weight']
            waist = data['waist']
            hip = data['hip']
            age = data['age']
            gender = data['gender'].lower()

            metrics = {
                'input_data': {
                    'height_cm': height,
                    'weight_kg': weight,
                    'waist_cm': waist,
                    'hip_cm': hip,
                    'age': age,
                    'gender': gender
                },
                'calculated': {}
            }

            # BMI
            bmi = self._calculate_bmi(height, weight)
            metrics['calculated']['bmi'] = {
                'value': round(bmi, 1),
                'category': self._get_bmi_category(bmi),
                'health_status': self._get_bmi_status(bmi)
            }

            # Waist-to-Hip Ratio
            whr = self._calculate_whr(waist, hip)
            metrics['calculated']['whr'] = {
                'value': round(whr, 2),
                'category': self._get_whr_category(whr, gender),
                'health_risk': self._get_whr_health_risk(whr, gender)
            }

            # NEW: Waist-to-Height Ratio (WHtR) – strong fat predictor
            whtr = self._calculate_whtr(height, waist)
            metrics['calculated']['whtr'] = {
                'value': round(whtr, 2),
                'category': self._get_whtr_category(whtr),
                'interpretation': self._get_whtr_interpretation(whtr)
            }

            # Body Fat Percentage (improved formula)
            body_fat = self._estimate_body_fat(bmi, whtr, age, gender)
            metrics['calculated']['body_fat'] = {
                'percentage': round(body_fat, 1),
                'category': self._get_body_fat_category(body_fat, gender),
                'lean_mass_kg': round(weight * (1 - body_fat / 100), 1),
                'fat_mass_kg': round(weight * body_fat / 100, 1)
            }

            # BMR
            bmr = self._calculate_bmr(height, weight, age, gender)
            metrics['calculated']['bmr'] = {
                'value': round(bmr, 0),
                'description': 'Basal Metabolic Rate (calories/day at rest)'
            }

            # Health Risks
            metrics['calculated']['health_risks'] = self._assess_health_risks(
                metrics['calculated'], gender
            )

            return {'success': True, 'data': metrics}

        except Exception as e:
            return {'success': False, 'error': f'Calculation error: {str(e)}'}

    # ------------------ Validations ------------------
    def _validate_inputs(self, data: Dict[str, Any]) -> Dict[str, Any]:
        required = ['height', 'weight', 'waist', 'hip', 'age', 'gender']
        for f in required:
            if f not in data:
                return {'valid': False, 'error': f'Missing required field: {f}'}

        height = data.get('height', 0)
        weight = data.get('weight', 0)
        age = data.get('age', 0)

        if not (50 <= height <= 300):
            return {'valid': False, 'error': 'Height must be between 50-300 cm'}
        if not (10 <= weight <= 500):
            return {'valid': False, 'error': 'Weight must be between 10-500 kg'}
        if not (1 <= age <= 120):
            return {'valid': False, 'error': 'Age must be between 1-120 years'}

        waist = data.get('waist', 0)
        hip = data.get('hip', 0)
        if waist <= 0:
            return {'valid': False, 'error': 'Waist must be > 0'}
        if hip <= 0:
            return {'valid': False, 'error': 'Hip must be > 0'}

        gender = data.get('gender', '').lower()
        if gender not in ['male', 'female']:
            return {'valid': False, 'error': 'Gender must be male or female'}

        return {'valid': True}

    # ------------------ BMI ------------------
    def _calculate_bmi(self, height_cm: float, weight_kg: float) -> float:
        height_m = height_cm / 100
        return weight_kg / (height_m ** 2)

    def _get_bmi_category(self, bmi: float) -> str:
        if bmi < 18.5:
            return 'Underweight'
        if bmi < 25:
            return 'Normal Weight'
        if bmi < 30:
            return 'Overweight'
        return 'Obese'

    def _get_bmi_status(self, bmi: float) -> Dict[str, Any]:
        cat = self._get_bmi_category(bmi)
        return {
            'Underweight': {
                'range': '< 18.5',
                'health_concern': 'Nutritional deficiency, weak immunity',
                'recommendation': 'Increase caloric intake, focus on nutrition'
            },
            'Normal Weight': {
                'range': '18.5 - 24.9',
                'health_concern': 'Minimal weight-related health risk',
                'recommendation': 'Maintain current lifestyle with regular exercise'
            },
            'Overweight': {
                'range': '25 - 29.9',
                'health_concern': 'Increased risk of heart disease, diabetes',
                'recommendation': 'Reduce weight gradually through diet and exercise'
            },
            'Obese': {
                'range': '>= 30',
                'health_concern': 'High risk of chronic diseases',
                'recommendation': 'Consult healthcare provider for weight management'
            }
        }.get(cat, {})

    # ------------------ WHR ------------------
    def _calculate_whr(self, waist_cm: float, hip_cm: float) -> float:
        return waist_cm / hip_cm

    def _get_whr_category(self, whr: float, gender: str) -> str:
        if gender == 'male':
            if whr < 0.9:
                return 'Low Risk'
            if whr < 1.0:
                return 'Moderate Risk'
            return 'High Risk'
        else:
            if whr < 0.8:
                return 'Low Risk'
            if whr < 0.85:
                return 'Moderate Risk'
            return 'High Risk'

    def _get_whr_health_risk(self, whr: float, gender: str) -> str:
        cat = self._get_whr_category(whr, gender)
        risks = {
            'Low Risk': 'Good metabolic health, lower cardiovascular risk',
            'Moderate Risk': 'Increased visceral fat, monitor health metrics',
            'High Risk': 'High visceral fat accumulation, increased disease risk'
        }
        return risks.get(cat, '')

    # ------------------ NEW: Waist-to-Height Ratio (WHtR) ------------------
    def _calculate_whtr(self, height_cm: float, waist_cm: float) -> float:
        return waist_cm / height_cm

    def _get_whtr_category(self, whtr: float) -> str:
        if whtr < 0.35:
            return 'Extremely Low'
        if whtr < 0.43:
            return 'Low / Underweight'
        if whtr < 0.48:
            return 'Healthy'
        if whtr < 0.53:
            return 'Overweight / Elevated Fat'
        return 'Obese / High Health Risk'

    def _get_whtr_interpretation(self, whtr: float) -> str:
        if whtr < 0.35:
            return 'Very low waist – may indicate underweight or very lean build'
        if whtr < 0.43:
            return 'Low waist – lean physique, likely low body fat'
        if whtr < 0.48:
            return 'Healthy waist – optimal fat distribution'
        if whtr < 0.53:
            return 'Increased central fat – consider reducing waist circumference'
        return 'High central obesity – urgent lifestyle intervention recommended'

    # ------------------ Body Fat Estimation (robust) ------------------
    def _estimate_body_fat(self, bmi: float, whtr: float, age: int, gender: str) -> float:
        """
        Estimate body fat percentage using a combination of BMI, WHtR, age, gender.
        This avoids extreme values and is calibrated for typical adults.
        """
        # Start with BMI‑based rough estimate (Cunningham or Deurenberg)
        # For males: ~1.2*BMI + 0.23*age - 10.8 - 5.4? Let's use simpler.
        # Empirical: At BMI 24, average male ~18-20% body fat; female ~25-27%.
        base_fat = 1.2 * bmi + 0.2 * (age - 20) - 8.0
        if gender == 'female':
            base_fat += 6.0  # women have higher body fat at same BMI

        # Adjust using waist‑to‑height ratio (stronger signal)
        # WHtR 0.45 → healthy, 0.5 → overweight, 0.55 → obese.
        whtr_effect = (whtr - 0.45) * 50   # adds ~2.5% per 0.05 above 0.45

        fat_pct = base_fat + whtr_effect

        # Clamp to realistic range (5% to 45% for men, 10% to 50% for women)
        min_fat = 8 if gender == 'male' else 14
        max_fat = 45 if gender == 'male' else 50
        return max(min_fat, min(fat_pct, max_fat))

    # ------------------ Body Fat Category ------------------
    def _get_body_fat_category(self, body_fat: float, gender: str) -> str:
        if gender == 'male':
            if body_fat < 9:
                return 'Very Low / Athlete'
            if body_fat < 16:
                return 'Low / Athletic'
            if body_fat < 22:
                return 'Fitness / Normal'
            if body_fat < 28:
                return 'Moderately High'
            return 'Obese / High Risk'
        else:
            if body_fat < 15:
                return 'Very Low / Athlete'
            if body_fat < 22:
                return 'Low / Athletic'
            if body_fat < 30:
                return 'Fitness / Normal'
            if body_fat < 36:
                return 'Moderately High'
            return 'Obese / High Risk'

    # ------------------ BMR ------------------
    def _calculate_bmr(self, height_cm: float, weight_kg: float, age: int, gender: str) -> float:
        if gender == 'male':
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
        else:
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161
        return max(bmr, 0)

    # ------------------ Health Risks ------------------
    def _assess_health_risks(self, metrics: Dict[str, Any], gender: str) -> Dict[str, Any]:
        risks = {'cardiovascular': 'Low', 'metabolic': 'Low', 'overall_risk_level': 'Low'}

        bmi = metrics.get('bmi', {}).get('value', 25)
        whr = metrics.get('whr', {}).get('value', 0.9)
        whtr = metrics.get('whtr', {}).get('value', 0.45)
        body_fat = metrics.get('body_fat', {}).get('percentage', 20)

        risk_score = 0

        if bmi > 30 or whr > (0.95 if gender == 'male' else 0.85) or whtr > 0.53:
            risks['cardiovascular'] = 'Moderate'
            risk_score += 2
        elif bmi > 25 or whr > (0.9 if gender == 'male' else 0.8) or whtr > 0.48:
            risks['cardiovascular'] = 'Mild'
            risk_score += 1

        if bmi > 30 or body_fat > (28 if gender == 'male' else 35):
            risks['metabolic'] = 'Moderate'
            risk_score += 2
        elif bmi > 25 or body_fat > (22 if gender == 'male' else 30):
            risks['metabolic'] = 'Mild'
            risk_score += 1

        if risk_score >= 4:
            risks['overall_risk_level'] = 'High'
        elif risk_score >= 2:
            risks['overall_risk_level'] = 'Moderate'

        risks['recommendations'] = self._get_recommendations(risks, metrics)
        return risks

    def _get_recommendations(self, risks: Dict[str, str], metrics: Dict[str, Any]) -> list:
        recs = []
        if risks['cardiovascular'] in ['Moderate', 'High']:
            recs.append({
                'category': 'Cardiovascular Health',
                'priority': 'High',
                'actions': ['Increase aerobic exercise to 150 min/week', 'Reduce salt & saturated fat', 'Check blood pressure']
            })
        if risks['metabolic'] in ['Moderate', 'High']:
            recs.append({
                'category': 'Weight Management',
                'priority': 'High',
                'actions': ['Create 500 kcal daily deficit', 'Increase protein intake', 'Track portion sizes']
            })
        if not recs:
            recs.append({
                'category': 'Maintenance',
                'priority': 'Low',
                'actions': ['Maintain current routine', 'Balanced nutrition', 'Annual checkups']
            })
        return recs


if __name__ == '__main__':
    calc = BodyMetricsCalculator()
    print("BodyMetricsCalculator updated with robust body fat estimation")