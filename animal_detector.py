
def detect_animals(model, frame, animal_classes, confidence_threshold=0.35):

    results = model.predict(
        source=frame,
        conf=confidence_threshold,
        verbose=False
    )

    detections = []

    for result in results:

        if result.boxes is None:
            continue

        for box in result.boxes:

            class_id = int(box.cls[0].item())
            label = result.names[class_id].lower()

            if label in animal_classes:

                x1, y1, x2, y2 = map(
                    int, box.xyxy[0].tolist()
                )

                detections.append({
                    "label": label,
                    "confidence": float(box.conf[0].item()),
                    "box": (x1, y1, x2, y2)
                })

    return detections
