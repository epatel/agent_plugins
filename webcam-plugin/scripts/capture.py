#!/usr/bin/env python3
"""Webcam capture - grabs a frame and saves as JPG."""
import sys
import json
import cv2

def capture(output="/tmp/webcam_photo.jpg", warmup=10, camera=0):
    cap = cv2.VideoCapture(camera)
    if not cap.isOpened():
        return {"error": "Could not open camera"}
    for _ in range(warmup):
        cap.read()
    ret, frame = cap.read()
    cap.release()
    if not ret:
        return {"error": "Could not read frame"}
    cv2.imwrite(output, frame)
    h, w = frame.shape[:2]
    return {"path": output, "width": w, "height": h}

if __name__ == "__main__":
    output = sys.argv[1] if len(sys.argv) > 1 else "/tmp/webcam_photo.jpg"
    warmup = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    camera = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    result = capture(output, warmup, camera)
    print(json.dumps(result))
