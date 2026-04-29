"""
PostureAnalyzer Backend
Professional Posture Analysis & Health Coaching Platform
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
from datetime import datetime
import json

from models.posture import PostureAnalyzer
from models.metrics import BodyMetricsCalculator
from services.risk_assessment import RiskAssessmentService
from services.correction_service import CorrectionService
from services.biomechanical_engine import BiomechanicalEngine   # <-- new import

# Configuration
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# Create Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize services
posture_analyzer = PostureAnalyzer()
metrics_calculator = BodyMetricsCalculator()
risk_service = RiskAssessmentService()
correction_service = CorrectionService()
biomech_engine = BiomechanicalEngine()   # <-- new instance


def allowed_file(filename):
    """Check if file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# ======================== HEALTH CHECK ========================
@app.route('/api/health', methods=['GET'])
def health_check():
    """API health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'PostureAnalyzer API v1.0'
    }), 200


# ======================== POSTURE ANALYSIS ========================
@app.route('/api/analyze/posture', methods=['POST'])
def analyze_posture():
    """
    Analyze posture from uploaded image
    Expected: image file
    Returns: posture metrics, deviations, risk assessment, and biomechanical analysis
    """
    try:
        # Validate request
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400

        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400

        if not allowed_file(file.filename):
            return jsonify({'error': 'Only image files allowed (jpg, jpeg, png, gif)'}), 400

        # Save file
        filename = secure_filename(f"posture_{datetime.now().timestamp()}_{file.filename}")
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Analyze posture
        posture_data = posture_analyzer.analyze(filepath)

        if not posture_data['success']:
            os.remove(filepath)
            return jsonify({
                'error': posture_data.get('error', 'Failed to analyze posture')
            }), 400

        # Get biomechanical analysis from the new engine
        metrics_for_engine = posture_data.get('metrics', {})
        biomech_results = biomech_engine.analyze(metrics_for_engine)

        # Build detailed analysis
        analysis_result = {
            'image_id': filename,
            'posture_metrics': posture_data,
            'deviations': posture_analyzer.get_deviations(posture_data),
            'risk_factors': risk_service.assess_risks(posture_data),
            'corrections': correction_service.get_corrections(posture_data),
            'biomechanical_analysis': biomech_results,   # <-- added
            'timestamp': datetime.now().isoformat()
        }

        return jsonify(analysis_result), 200

    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500


# ======================== BODY METRICS ========================
@app.route('/api/analyze/metrics', methods=['POST'])
def calculate_body_metrics():
    """ (unchanged) """
    try:
        data = request.get_json()
        required = ['height', 'weight', 'waist', 'hip', 'age', 'gender']
        if not all(field in data for field in required):
            return jsonify({'error': 'Missing required fields'}), 400

        metrics = metrics_calculator.calculate(data)
        if not metrics['success']:
            return jsonify({'error': metrics.get('error', 'Calculation failed')}), 400

        metrics_analysis = {
            'metrics': metrics['data'],
            'risk_assessment': risk_service.assess_body_metrics(metrics['data']),
            'recommendations': correction_service.get_metric_recommendations(metrics['data']),
            'timestamp': datetime.now().isoformat()
        }
        return jsonify(metrics_analysis), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500


# ======================== COMBINED ANALYSIS ========================
@app.route('/api/analyze/comprehensive', methods=['POST'])
def comprehensive_analysis():
    """ (unchanged) """
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        file = request.files['image']
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid image file'}), 400

        try:
            metrics_json = request.form.get('metrics')
            body_data = json.loads(metrics_json) if metrics_json else {}
        except json.JSONDecodeError:
            return jsonify({'error': 'Invalid metrics JSON'}), 400

        filename = secure_filename(f"comprehensive_{datetime.now().timestamp()}_{file.filename}")
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        posture_data = posture_analyzer.analyze(filepath)
        if not posture_data['success']:
            os.remove(filepath)
            return jsonify({'error': 'Posture analysis failed'}), 400

        metrics_data = None
        if body_data:
            metrics = metrics_calculator.calculate(body_data)
            if metrics['success']:
                metrics_data = metrics['data']

        combined_result = {
            'analysis_type': 'comprehensive',
            'image_id': filename,
            'posture': {
                'metrics': posture_data,
                'deviations': posture_analyzer.get_deviations(posture_data),
                'corrections': correction_service.get_corrections(posture_data)
            },
            'body_metrics': metrics_data,
            'integrated_risks': risk_service.assess_combined(posture_data, metrics_data),
            'personalized_plan': correction_service.create_improvement_plan(
                posture_data, metrics_data
            ),
            'timestamp': datetime.now().isoformat()
        }
        return jsonify(combined_result), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500


# ======================== COACH NETWORK ========================
@app.route('/api/coaches', methods=['GET'])
def get_coaches():
    """ (unchanged) """
    try:
        specialty = request.args.get('specialty')
        location = request.args.get('location')
        min_rating = request.args.get('rating', 0, type=float)
        coaches = [
            {'id': 1, 'name': 'Arjun Sharma', 'specialty': 'Posture Correction',
             'qualifications': ['NASM-CPT', 'Posture Specialist'], 'experience': 8,
             'rating': 4.8, 'location': 'Delhi', 'hourly_rate': 500,
             'bio': 'Expert in correcting postural deviations and spinal health',
             'image': 'https://via.placeholder.com/150'},
            {'id': 2, 'name': 'Priya Verma', 'specialty': 'Fitness Coaching',
             'qualifications': ['ACE-CPT', 'Nutrition Coach'], 'experience': 6,
             'rating': 4.6, 'location': 'Delhi', 'hourly_rate': 400,
             'bio': 'Personalized fitness plans tailored to your body composition',
             'image': 'https://via.placeholder.com/150'},
            {'id': 3, 'name': 'Rohan Patel', 'specialty': 'Sports Performance',
             'qualifications': ['NASM-CPT', 'Sports Nutritionist'], 'experience': 10,
             'rating': 4.9, 'location': 'Delhi', 'hourly_rate': 600,
             'bio': 'Optimize athletic performance and prevent injuries',
             'image': 'https://via.placeholder.com/150'}
        ]
        if specialty:
            coaches = [c for c in coaches if specialty.lower() in c['specialty'].lower()]
        if location:
            coaches = [c for c in coaches if location.lower() in c['location'].lower()]
        coaches = [c for c in coaches if c['rating'] >= min_rating]
        return jsonify({'coaches': coaches, 'total': len(coaches), 'timestamp': datetime.now().isoformat()}), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500


@app.route('/api/coaches/<int:coach_id>', methods=['GET'])
def get_coach_details(coach_id):
    """ (unchanged) """
    try:
        coach = {
            'id': coach_id,
            'name': 'Arjun Sharma',
            'specialty': 'Posture Correction',
            'qualifications': ['NASM-CPT', 'Posture Specialist'],
            'experience': 8,
            'rating': 4.8,
            'location': 'Delhi',
            'hourly_rate': 500,
            'bio': 'Expert in correcting postural deviations and spinal health',
            'certifications': ['National Academy of Sports Medicine', 'International Association of Posture Specialists'],
            'reviews': [{'user': 'Rahul M.', 'rating': 5, 'comment': 'Amazing results in just 4 weeks!'}],
            'availability': {
                'monday': ['10:00', '11:00', '14:00', '15:00', '16:00'],
                'tuesday': ['10:00', '11:00', '14:00', '15:00', '16:00'],
                'wednesday': ['10:00', '11:00', '14:00', '15:00'],
                'thursday': ['10:00', '11:00', '14:00', '15:00', '16:00'],
                'friday': ['10:00', '11:00', '14:00', '15:00', '16:00']
            }
        }
        return jsonify(coach), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500


# ======================== USER PROFILE (Mock) ========================
@app.route('/api/user/profile', methods=['GET'])
def get_user_profile():
    """ (unchanged) """
    try:
        profile = {
            'id': 'user_001',
            'name': 'John Doe',
            'email': 'john@example.com',
            'analysis_history': [],
            'saved_coaches': [],
            'created_at': '2024-01-15'
        }
        return jsonify(profile), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500


# ======================== ERROR HANDLERS ========================
@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({'error': 'File too large. Maximum size: 10MB'}), 413

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)