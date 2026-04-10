---
name: macos-screenshot
description: Use when the user asks to take a screenshot, capture the screen, or see what's on their display. Triggers on "take a screenshot", "screenshot", "capture screen", "grab the screen", "what's on my screen", "show me my screen"
---

# macOS Screenshot

Capture a screenshot on macOS using the bundled script (wraps the built-in `screencapture` command).

## Steps

1. **Capture a screenshot** using the plugin's bundled script:
   ```bash
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/screenshot.py [output_path] [mode] [display]
   ```
   - `output_path`: where to save (default: `/tmp/screenshot.jpg`)
   - `mode`: `full` (default), `window` (interactive pick), or `region` (interactive select)
   - `display`: display number for multi-monitor setups (default: main display)

2. **Check the result** — the script outputs JSON:
   ```json
   {"path": "/tmp/screenshot.jpg", "size_bytes": 524288}
   ```
   If there's an error: `{"error": "screencapture failed: ..."}`

3. **Show the screenshot** — use the **Read** tool on the output path to display it.

4. **Describe** what you see in the screenshot to the user.

## Notes

- No extra dependencies required — uses macOS built-in `screencapture`
- The `-x` flag suppresses the shutter sound
- `window` and `region` modes require user interaction (clicking/dragging)
- For automated/non-interactive use, stick with `full` mode

## Common Issues

- **Permission denied**: Grant Screen Recording permission in System Settings > Privacy & Security > Screen Recording
- **Black screenshot**: Some apps (DRM content) block screen capture
- **Wrong display**: Use display number (1, 2, ...) to target a specific monitor
