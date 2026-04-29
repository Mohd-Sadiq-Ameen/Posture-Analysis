"""
Posture Analysis Model using MediaPipe
Detects body posture deviations from images
"""

import cv2
import numpy as np
from typing import Dict, List, Any
import os
import mediapipe as mp

class PostureAnalyzer:
    """Analyzes posture from images using MediaPipe pose estimation"""

    def __init__(self):
        """Initialize MediaPipe Pose"""
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=True,
            model_complexity=1,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.keypoints = [
            'nose', 'left_eye', 'right_eye', 'left_ear', 'right_ear',
            'left_shoulder', 'right_shoulder', 'left_elbow', 'right_elbow',
            'left_wrist', 'right_wrist', 'left_hip', 'right_hip',
            'left_knee', 'right_knee', 'left_ankle', 'right_ankle'
        ]

    def analyze(self, image_path: str) -> Dict[str, Any]:
        """Analyze posture from image"""
        try:
            if not os.path.exists(image_path):
                return {'success': False, 'error': 'Image file not found'}
            image = cv2.imread(image_path)
            if image is None:
                return {'success': False, 'error': 'Failed to read image'}
            height, width = image.shape[:2]
            keypoints_data = self._detect_pose(image)
            if not keypoints_data:
                return {'success': False, 'error': 'No person detected. Ensure full body is visible.'}
            metrics = self._calculate_metrics(keypoints_data, width, height)
            return {
                'success': True,
                'image_dimensions': {'width': width, 'height': height},
                'keypoints': keypoints_data,
                'metrics': metrics,
                'confidence': 0.95
            }
        except Exception as e:
            return {'success': False, 'error': f'Analysis error: {str(e)}'}

    def _detect_pose(self, image) -> Dict[str, List[float]]:
        """Detect keypoints using MediaPipe"""
        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.pose.process(rgb)
        if not results.pose_landmarks:
            return {}
        h, w, _ = image.shape
        keypoints = {}
        landmark_names = {
            'nose': 0, 'left_eye': 2, 'right_eye': 5,
            'left_ear': 3, 'right_ear': 6,
            'left_shoulder': 11, 'right_shoulder': 12,
            'left_elbow': 13, 'right_elbow': 14,
            'left_wrist': 15, 'right_wrist': 16,
            'left_hip': 23, 'right_hip': 24,
            'left_knee': 25, 'right_knee': 26,
            'left_ankle': 27, 'right_ankle': 28
        }
        for name, idx in landmark_names.items():
            lm = results.pose_landmarks.landmark[idx]
            keypoints[name] = [lm.x * w, lm.y * h, lm.visibility]
        return keypoints

    # ------------------ ANGLE HELPERS ------------------
    def _calculate_angle(self, p1: np.ndarray, p2: np.ndarray, p3: np.ndarray) -> float:
        v1 = p1 - p2
        v2 = p3 - p2
        cos = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-6)
        return float(np.degrees(np.arccos(np.clip(cos, -1.0, 1.0))))

    def _angle_between_vectors(self, v1, v2):
        cos = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-6)
        return np.degrees(np.arccos(np.clip(cos, -1.0, 1.0)))

    def _calculate_angles(self, keypoints: Dict) -> Dict[str, float]:
        def get(kp): return np.array(keypoints[kp][:2])
        nose, leye, reye = get('nose'), get('left_eye'), get('right_eye')
        eye_mid = (leye + reye) / 2
        head_tilt = self._calculate_angle(nose, eye_mid, np.array([nose[0], nose[1] + 100]))
        l_sh, r_sh = get('left_shoulder'), get('right_shoulder')
        shoulder_level = abs(l_sh[1] - r_sh[1])
        l_hip, r_hip = get('left_hip'), get('right_hip')
        sh_mid = (l_sh + r_sh) / 2
        hip_mid = (l_hip + r_hip) / 2
        spine = self._calculate_angle(sh_mid, hip_mid, np.array([hip_mid[0], hip_mid[1] + 100]))
        l_knee, r_knee = get('left_knee'), get('right_knee')
        l_ankle, r_ankle = get('left_ankle'), get('right_ankle')
        left_knee_angle = self._calculate_angle(l_hip, l_knee, l_ankle)
        right_knee_angle = self._calculate_angle(r_hip, r_knee, r_ankle)
        return {
            'head_tilt': head_tilt,
            'shoulder_level': shoulder_level,
            'spine_angle': spine,
            'left_knee': left_knee_angle,
            'right_knee': right_knee_angle
        }

    # ------------------ BIOMECHANICAL METRICS ------------------
    def _calculate_foot_angle(self, keypoints):
        hip = np.array(keypoints['left_hip'][:2])
        ankle = np.array(keypoints['left_ankle'][:2])
        leg_vec = ankle - hip
        vertical = np.array([0, 1])
        angle = self._angle_between_vectors(leg_vec, vertical)
        sign = -1 if ankle[0] < hip[0] else 1
        return angle * sign

    def _calculate_pelvic_tilt(self, keypoints):
        lh = keypoints['left_hip']; rh = keypoints['right_hip']
        ls = keypoints['left_shoulder']; rs = keypoints['right_shoulder']
        hip_z = (lh[2] + rh[2]) / 2
        sh_z = (ls[2] + rs[2]) / 2
        diff = sh_z - hip_z
        if diff > 0.05: return ('anterior', diff)
        if diff < -0.05: return ('posterior', diff)
        return ('neutral', diff)

    def _calculate_neck_tilt(self, keypoints):
        ear = np.array(keypoints.get('left_ear', keypoints.get('right_ear'))[:2])
        shoulder = np.array(keypoints.get('left_shoulder', keypoints.get('right_shoulder'))[:2])
        vec = shoulder - ear
        return self._angle_between_vectors(vec, np.array([0, 1]))

    def _calculate_wrist_flexion(self, keypoints):
        elbow = keypoints.get('left_elbow')
        wrist = keypoints.get('left_wrist')
        if not elbow or not wrist: return 0
        vec = np.array(wrist[:2]) - np.array(elbow[:2])
        return self._angle_between_vectors(vec, np.array([1, 0]))

    def _calculate_arm_rotation(self, keypoints):
        sh = keypoints.get('left_shoulder')
        el = keypoints.get('left_elbow')
        wr = keypoints.get('left_wrist')
        if not all([sh, el, wr]): return "neutral"
        if wr[2] < el[2] and el[2] < sh[2]: return "internal_rotation_dominance"
        return "neutral"

    # ------------------ ALIGNMENT & SYMMETRY ------------------
    def _calculate_alignment(self, keypoints: Dict, width: int, height: int) -> Dict[str, Any]:
        cx = width / 2
        head_off = abs(keypoints['nose'][0] - cx) / cx * 100
        l_sh = keypoints['left_shoulder'][0]; r_sh = keypoints['right_shoulder'][0]
        l_hip = keypoints['left_hip'][0]; r_hip = keypoints['right_hip'][0]
        sh_mid = (l_sh + r_sh) / 2
        hip_mid = (l_hip + r_hip) / 2
        vert_off = abs(sh_mid - hip_mid) / cx * 100
        overall = max(0, 100 - (head_off + vert_off) / 2)
        return {'head_offset_percent': round(head_off, 2), 'vertical_alignment_percent': round(vert_off, 2), 'overall_alignment_score': round(overall, 1)}

    def _calculate_symmetry(self, keypoints: Dict) -> Dict[str, float]:
        def y(k): return keypoints[k][1]
        sh_diff = abs(y('left_shoulder') - y('right_shoulder'))
        hip_diff = abs(y('left_hip') - y('right_hip'))
        knee_diff = abs(y('left_knee') - y('right_knee'))
        maxd = 100
        shoulders = max(0, 100 - (sh_diff / maxd) * 100)
        hips = max(0, 100 - (hip_diff / maxd) * 100)
        knees = max(0, 100 - (knee_diff / maxd) * 100)
        overall = (shoulders + hips + knees) / 3
        return {
            'shoulders': round(min(shoulders, 100), 1),
            'hips': round(min(hips, 100), 1),
            'knees': round(min(knees, 100), 1),
            'overall': round(min(overall, 100), 1)
        }

    # ------------------ MAIN METRICS ------------------
    def _calculate_metrics(self, keypoints: Dict, width: int, height: int) -> Dict[str, Any]:
        return {
            'angles': self._calculate_angles(keypoints),
            'alignment': self._calculate_alignment(keypoints, width, height),
            'symmetry': self._calculate_symmetry(keypoints),
            'foot_angle': self._calculate_foot_angle(keypoints),
            'pelvic_tilt': self._calculate_pelvic_tilt(keypoints),
            'neck_tilt': self._calculate_neck_tilt(keypoints),
            'wrist_flexion': self._calculate_wrist_flexion(keypoints),
            'arm_rotation': self._calculate_arm_rotation(keypoints),
        }

    # ------------------ DEVIATIONS ------------------
    def get_deviations(self, analysis_data: Dict[str, Any]) -> Dict[str, Any]:
        if not analysis_data.get('success'):
            return {'error': 'Invalid analysis data'}
        metrics = analysis_data.get('metrics', {})
        angles = metrics.get('angles', {})
        alignment = metrics.get('alignment', {})
        symmetry = metrics.get('symmetry', {})
        deviations = {'detected': [], 'severity_score': 0}
        if alignment.get('head_offset_percent', 0) > 10:
            deviations['detected'].append({'type': 'forward_head_posture', 'severity': 'moderate', 'description': 'Head forward relative to shoulders', 'risk': 'Neck pain, headaches'})
        if angles.get('shoulder_level', 0) > 15:
            deviations['detected'].append({'type': 'uneven_shoulders', 'severity': 'mild', 'description': 'Shoulders not level', 'risk': 'Muscle imbalance'})
        spine = angles.get('spine_angle', 90)
        if abs(spine - 90) > 15:
            deviations['detected'].append({'type': 'spinal_misalignment', 'severity': 'moderate', 'description': 'Spine deviation', 'risk': 'Back pain, disc issues'})
        if symmetry.get('overall', 100) < 85:
            deviations['detected'].append({'type': 'body_asymmetry', 'severity': 'moderate', 'description': 'Left‑right asymmetry', 'risk': 'Musculoskeletal imbalance'})
        severity_weights = {'mild': 1, 'moderate': 2, 'severe': 3}
        if deviations['detected']:
            total = sum(severity_weights.get(d['severity'], 1) for d in deviations['detected'])
            deviations['severity_score'] = min(total * 20, 100)
        return deviations

if __name__ == '__main__':
    analyzer = PostureAnalyzer()
    print("PostureAnalyzer with MediaPipe and biomechanical metrics initialized successfully")