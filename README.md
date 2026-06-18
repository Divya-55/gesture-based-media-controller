# Gesture-Based Media Controller using Computer Vision

## About

This project allows users to control media playback using hand gestures captured through a webcam. Instead of relying on a keyboard or mouse, the system recognizes predefined gestures and performs actions such as play/pause, volume adjustment, and skipping forward.

The project uses MediaPipe for hand landmark detection, OpenCV for real-time video processing, and PyAutoGUI to interact with system media controls.

## Features

* Real-time hand tracking using a webcam
* Hand gesture recognition using MediaPipe
* Play/Pause media control
* Volume Up and Volume Down controls
* Skip Forward functionality
* Cooldown mechanism to prevent repeated actions
* Hands-free media interaction

## Tech Stack

* Python
* OpenCV
* MediaPipe
* PyAutoGUI

## How It Works

The webcam continuously captures video frames and detects hand landmarks in real time. Based on the position of the fingers, the application identifies specific gestures and maps them to media control actions.

Supported gestures:

* **Thumb Up** → Increase Volume
* **Index Finger** → Decrease Volume
* **Open Palm** → Play/Pause Media
* **Two Fingers** → Skip Forward

To improve usability, a cooldown mechanism is implemented to avoid accidental repeated actions.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python gesture_controller.py
```

Press **Q** to close the application.

## Project Highlights

* Developed a real-time hand gesture recognition system using OpenCV and MediaPipe to control media playback through webcam-based hand tracking.
* Extracted and analyzed 21 hand landmarks to identify gestures for play/pause, volume control, and media navigation without physical input devices.
* Integrated gesture recognition with system-level media controls using PyAutoGUI and implemented cooldown mechanisms to prevent repeated actions.
* Built a low-latency computer vision pipeline for hands-free human-computer interaction using live video streams.


## Author

Divya
