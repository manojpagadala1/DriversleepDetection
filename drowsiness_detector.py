"""Face Mesh and Eye Aspect Ratio based drowsiness detection."""
import time
import cv2
import mediapipe as mp
import numpy as np

# Six landmarks around each eye: outer corner, upper/lower points, inner corner.
LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]

def eye_aspect_ratio(points):
    """Calculate EAR from six (x, y) eye landmark coordinates."""
    p = np.asarray(points, dtype=np.float32)
    vertical_1 = np.linalg.norm(p[1] - p[5])
    vertical_2 = np.linalg.norm(p[2] - p[4])
    horizontal = np.linalg.norm(p[0] - p[3])
    if horizontal == 0:
        return 0.0
    return float((vertical_1 + vertical_2) / (2.0 * horizontal))

class DrowsinessDetector:
    def __init__(self, ear_threshold=0.21, closed_eye_seconds=1.5):
        self.ear_threshold = ear_threshold
        self.closed_eye_seconds = closed_eye_seconds
        self.closed_since = None
        self.face_mesh = mp.solutions.face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5,
        )

    def process(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb)
        now = time.monotonic()

        if not results.multi_face_landmarks:
            self.closed_since = None
            return {"status": "NO FACE", "ear": None, "closed_seconds": 0.0}

        landmarks = results.multi_face_landmarks[0].landmark
        height, width = frame.shape[:2]

        def coords(indices):
            return [(landmarks[i].x * width, landmarks[i].y * height)
                    for i in indices]

        left_points = coords(LEFT_EYE)
        right_points = coords(RIGHT_EYE)
        left_ear = eye_aspect_ratio(left_points)
        right_ear = eye_aspect_ratio(right_points)
        ear = (left_ear + right_ear) / 2.0

        for eye_points in (left_points, right_points):
            for x, y in eye_points:
                cv2.circle(frame, (int(x), int(y)), 2, (255, 200, 0), -1)

        if ear < self.ear_threshold:
            if self.closed_since is None:
                self.closed_since = now
            closed_seconds = now - self.closed_since
        else:
            self.closed_since = None
            closed_seconds = 0.0

        status = ("DROWSY" if closed_seconds >= self.closed_eye_seconds
                  else "ALERT")
        return {
            "status": status,
            "ear": ear,
            "closed_seconds": closed_seconds,
        }

    def close(self):
        self.face_mesh.close()
