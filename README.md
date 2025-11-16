# Waste Detection System

A real-time waste detection system using YOLO11 and Arduino integration for automated waste sorting.

## Features

- Real-time object detection using YOLO11 model
- Classification of biodegradable vs non-biodegradable waste
- Arduino servo control for automated sorting
- Webcam-based detection system

## Requirements

- Python 3.11+
- OpenCV
- Ultralytics YOLO
- PySerial
- YOLO11 model file (yolo11m.pt)

## Installation

```bash
pip install ultralytics opencv-python pyserial
```

## Configuration

- Update `MODEL_PATH` to point to your YOLO11 model file
- Set `SERIAL_PORT` to your Arduino's COM port (default: COM5)
- Adjust `CONF_THRESHOLD` for detection sensitivity
- Configure `BIODEGRADABLE` class IDs based on your model's classes

## Usage

```bash
python WASTE_DETECTION.py
```

Press `ESC` to quit the application.

## Hardware

- USB Webcam
- Arduino with servo motor
- Serial connection at 9600 baud

## License

MIT

