# Edge AI-Based Wildlife Monitoring Camera Trap

An AI-powered wildlife monitoring prototype that uses computer vision to detect and identify animals through a camera feed.

## Project Overview

This project explores an Edge AI-based wildlife monitoring system designed to detect animal activity and identify supported animal categories using computer vision.

The current software prototype uses a laptop webcam, OpenCV motion detection, and a YOLO object detection model to identify animals and automatically save images when detections occur.

## Technologies Used

- Python
- OpenCV
- YOLOv8
- Ultralytics
- Computer Vision
- Edge AI Concepts

## Current Prototype Features

- Live camera feed using a webcam.
- Motion detection using OpenCV.
- Animal detection using YOLOv8.
- Detection of supported animal categories.
- Bounding boxes and confidence scores.
- Automatic image capture and storage.
- Local processing without cloud-based inference.

## Supported Animal Categories

The current YOLO model supports these animal categories:

- Bird
- Cat
- Dog
- Horse
- Sheep
- Cow
- Elephant
- Bear
- Zebra
- Giraffe

## Project Structure

```text
edge-ai-wildlife-monitoring/
├── app.py
├── animal_detector.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── captures/
└── models/
    └── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/kannanvijay761-sketch/edge-ai-wildlife-monitoring.git
cd edge-ai-wildlife-monitoring
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

The YOLOv8 model weights are downloaded automatically when required.

Press `q` in the camera window to stop the application, or use `Ctrl + C` in the terminal.

## Hardware Proposed

The planned hardware architecture includes:

- Raspberry Pi 4 Model B
- PIR motion sensor
- IR / Night Vision Camera
- Optional LoRa communication
- Solar power support

**Note:** The above hardware components are part of the proposed system design. The currently tested prototype uses a laptop webcam and software-based motion detection.

## Future Enhancements

- Raspberry Pi hardware integration.
- PIR sensor-based motion triggering.
- Night vision camera integration.
- Wildlife-specific AI model training.
- LoRa-based communication.
- Solar-powered operation.
- Remote wildlife monitoring dashboard.

## Project Guide

**Mrs. M. Jeba Paulin**

## Project Status

Software prototype implemented and tested using a laptop webcam and YOLOv8.

Hardware integration and additional communication features are planned for future development.

---

**Developed as an academic team project.**