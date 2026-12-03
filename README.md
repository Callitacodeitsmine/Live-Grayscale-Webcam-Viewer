# Live Grayscale Webcam Viewer

A lightweight Python script using **OpenCV** to capture real-time video from a webcam (or a video file) and display each frame in grayscale until the user exits.

## Features
- **Configurable Video Source:** Supports a webcam device index (default `0`) or a video file path via `VIDEO_SOURCE`.
- **Real-Time Grayscale Conversion:** Converts incoming BGR frames to grayscale using `cv2.COLOR_BGR2GRAY`.
- **Clean Exit & Resource Cleanup:** Exits when pressing `e` and releases the video capture device and OpenCV windows cleanly.

## Result

<div align="center">
<img src="Result/input.jpg" width="500">
  <img src="Result/input_gray.jpg" width="500">
</div>

## Prerequisites
- **Python 3.8+**
- **OpenCV (`opencv-python`)**:
  ```bash
  pip install opencv-python
