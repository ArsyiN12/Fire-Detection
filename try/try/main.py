from src.detection import detect_fire
from models.fire_detector import FireDetector
import cv2

def main():
    model = FireDetector()
    model.load_weights('path/to/weights.h5')

    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        fire_detected = detect_fire(frame, model)
        if fire_detected:
            cv2.putText(frame, "Fire Detected!", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow('Fire Detection', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
