"""
Real-Time Driver Drowsiness Detection System
Run: python main.py
Press Q or ESC to quit.
"""
import time
import cv2

from drowsiness_detector import DrowsinessDetector
from alarm import Alarm

CAMERA_INDEX = 0
EAR_THRESHOLD = 0.21
CLOSED_EYE_SECONDS = 1.5

def main():
    camera = cv2.VideoCapture(CAMERA_INDEX)
    if not camera.isOpened():
        print("ERROR: Could not open webcam. Check camera permissions or CAMERA_INDEX.")
        return

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    detector = DrowsinessDetector(
        ear_threshold=EAR_THRESHOLD,
        closed_eye_seconds=CLOSED_EYE_SECONDS,
    )
    alarm = Alarm("alarm.wav")

    print("Driver Drowsiness Detection started.")
    print("Keep your face visible to the camera. Press Q or ESC to quit.")

    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("ERROR: Unable to read from webcam.")
                break

            frame = cv2.flip(frame, 1)
            result = detector.process(frame)

            status = result["status"]
            if status == "DROWSY":
                alarm.start()
            else:
                alarm.stop()

            color = (0, 0, 255) if status == "DROWSY" else (0, 200, 0)
            cv2.rectangle(frame, (10, 10), (440, 145), (25, 25, 25), -1)
            cv2.putText(frame, f"Status: {status}", (25, 48),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
            cv2.putText(frame, f"EAR: {result['ear']:.3f}" if result["ear"] is not None
                        else "EAR: --", (25, 85),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, f"Closed: {result['closed_seconds']:.1f}s",
                        (25, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.65,
                        (255, 255, 255), 2)

            cv2.putText(frame, "Q / ESC: Quit", (20, frame.shape[0] - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

            cv2.imshow("Real-Time Driver Drowsiness Detection", frame)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
    finally:
        alarm.stop()
        alarm.close()
        detector.close()
        camera.release()
        cv2.destroyAllWindows()
        print("Application closed.")

if __name__ == "__main__":
    main()
