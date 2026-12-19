
import cv2
import time
from pathlib import Path
from ultralytics import YOLO

from config import CAMERA_INDEX, CONFIDENCE, MODEL_NAME, OUTPUT_DIR
from animal_detector import detect_animals

ANIMAL_CLASSES = {
    "bird", "cat", "dog", "horse", "sheep",
    "cow", "elephant", "bear", "zebra", "giraffe"
}

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading AI model...")
    model = YOLO(MODEL_NAME)

    camera = cv2.VideoCapture(CAMERA_INDEX)

    if not camera.isOpened():
        print("Camera not detected!")
        return

    print("Wildlife Monitoring Started!")
    previous_gray = None
    last_capture = 0

    try:
        while True:
            success, frame = camera.read()

            if not success:
                print("Unable to read camera frame.")
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (21, 21), 0)

            motion_detected = False

            if previous_gray is not None:
                difference = cv2.absdiff(previous_gray, gray)
                threshold = cv2.threshold(
                    difference, 25, 255, cv2.THRESH_BINARY
                )[1]

                motion_detected = cv2.countNonZero(threshold) > 5000

            previous_gray = gray

            if motion_detected and time.time() - last_capture > 5:
                detections = detect_animals(
                    model, frame, ANIMAL_CLASSES, CONFIDENCE
                )

                if detections:
                    last_capture = time.time()

                    for item in detections:
                        x1, y1, x2, y2 = item["box"]
                        label = f'{item["label"]} {item["confidence"]:.2f}'

                        cv2.rectangle(
                            frame, (x1, y1), (x2, y2), (0, 255, 0), 2
                        )

                        cv2.putText(
                            frame, label, (x1, max(20, y1 - 10)),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6, (0, 255, 0), 2
                        )

                    filename = OUTPUT_DIR / f"wildlife_{int(time.time())}.jpg"
                    cv2.imwrite(str(filename), frame)

                    print("Animal detected:", [d["label"] for d in detections])
                    print("Image saved:", filename)

            cv2.imshow("Edge AI Wildlife Monitoring", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
