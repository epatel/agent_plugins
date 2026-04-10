---
name: webcam-capture
description: Use when the user asks to take a photo, capture an image from a webcam, or look at what the camera sees. Triggers on "take a photo", "grab a picture", "webcam", "camera capture", "what does the camera see"
---

# Webcam Capture

Capture a photo from a webcam on macOS using the bundled capture script.

## Steps

1. **Capture a photo** using the plugin's bundled script:
   ```bash
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/capture.py [output_path] [warmup_frames] [camera_index]
   ```
   - Defaults: output=`/tmp/webcam_photo.jpg`, warmup=`10`, camera=`0`
   - Warmup frames let auto-exposure settle — increase if image is dark

2. **Check the result** — the script outputs JSON:
   ```json
   {"path": "/tmp/webcam_photo.jpg", "width": 1280, "height": 720}
   ```
   If there's an error: `{"error": "Could not open camera"}`

3. **Show the photo** — use the **Read** tool on the output path to display it.

4. **Describe** what you see in the photo to the user.

## First-time setup

If capture fails with an OpenCV import error:
```bash
python3 -m pip install opencv-python
```
Or use a venv:
```bash
python3 -m venv /tmp/webcam-venv && /tmp/webcam-venv/bin/pip install opencv-python
```
Then use `/tmp/webcam-venv/bin/python3` in place of `python3`.

## Common Issues

- **Dark image**: increase warmup frames (`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/capture.py /tmp/photo.jpg 30`)
- **Capture hangs**: the camera may be in use by another app
- **Wrong camera**: try camera index 1 or 2 instead of 0
