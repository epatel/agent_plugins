# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A collection of Claude Code plugins. Currently contains **webcam-plugin**, which captures photos from a macOS webcam using Python and OpenCV.

## Architecture

Each plugin follows the Claude Code plugin structure:

```
<plugin-name>/
  .claude-plugin/plugin.json   # Plugin metadata (name, version, description)
  scripts/                     # Implementation scripts
  skills/                      # Skill definitions (SKILL.md files with trigger keywords)
```

## webcam-plugin

- **scripts/capture.py** — Core capture logic using `cv2.VideoCapture`. Accepts CLI args: `output_path`, `warmup_frames`, `camera_index`. Returns JSON with path/dimensions or error.
- **skills/webcam-capture/SKILL.md** — Skill trigger definition and usage instructions.
- **Dependency**: `opencv-python` (`pip install opencv-python`)
- **Platform**: macOS only (uses AVFoundation camera backend)

## Running the Capture Script

```bash
python3 webcam-plugin/scripts/capture.py [output_path] [warmup_frames] [camera_index]
# Defaults: /tmp/webcam_photo.jpg, 10 warmup frames, camera index 0
```
