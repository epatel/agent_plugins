# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A collection of Claude Code plugins for macOS.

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

## macos-screenshot-plugin

- **scripts/screenshot.py** — Wraps macOS `screencapture`. Accepts CLI args: `output_path`, `mode` (full/window/region), `display`. Returns JSON with path/size or error.
- **skills/screenshot/SKILL.md** — Skill trigger definition and usage instructions.
- **Dependencies**: None (uses built-in `screencapture`)
- **Platform**: macOS only
