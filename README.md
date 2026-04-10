# Agent Plugins

A collection of plugins for [Claude Code](https://claude.ai/code).

## Plugins

### webcam-capture

Capture photos from your Mac's webcam directly from Claude Code. Uses Python and OpenCV.

**Setup:**

```bash
pip install opencv-python
```

**Usage:**

Ask Claude to "take a photo", "what does the camera see", or "grab a picture" — the skill triggers automatically.

You can also run the capture script directly:

```bash
python3 webcam-plugin/scripts/capture.py [output_path] [warmup_frames] [camera_index]
```

| Argument | Default | Description |
|----------|---------|-------------|
| `output_path` | `/tmp/webcam_photo.jpg` | Where to save the photo |
| `warmup_frames` | `10` | Frames to discard (lets auto-exposure settle) |
| `camera_index` | `0` | Camera device index |

**Troubleshooting:**

- **Dark images** — Increase `warmup_frames` to give the camera more time to adjust
- **Camera not found** — Make sure no other app is using the camera
- **Wrong camera** — Try a different `camera_index` if you have multiple cameras

### macos-screenshot

Capture screenshots on macOS directly from Claude Code. No extra dependencies — uses the built-in `screencapture` command.

**Usage:**

Ask Claude to "take a screenshot", "capture the screen", or "what's on my screen" — the skill triggers automatically.

You can also run the script directly:

```bash
python3 macos-screenshot-plugin/scripts/screenshot.py [output_path] [mode] [display]
```

| Argument | Default | Description |
|----------|---------|-------------|
| `output_path` | `/tmp/screenshot.jpg` | Where to save the screenshot |
| `mode` | `full` | `full`, `window` (interactive pick), or `region` (interactive select) |
| `display` | main | Display number for multi-monitor setups |

**Troubleshooting:**

- **Permission denied** — Grant Screen Recording permission in System Settings > Privacy & Security
- **Black screenshot** — Some apps with DRM block screen capture
- **Wrong display** — Use display number (1, 2, ...) to target a specific monitor

## Plugin Structure

Each plugin follows the Claude Code plugin convention:

```
<plugin-name>/
  .claude-plugin/plugin.json   # Metadata (name, version, description)
  scripts/                     # Implementation
  skills/                      # Skill definitions (SKILL.md)
```

## Requirements

- macOS
- Python 3
- opencv-python (webcam-capture only)
