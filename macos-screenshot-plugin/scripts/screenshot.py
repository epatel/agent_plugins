#!/usr/bin/env python3
"""macOS screenshot - captures the screen using screencapture."""
import sys
import json
import subprocess
import os

def screenshot(output="/tmp/screenshot.jpg", mode="full", display=None):
    cmd = ["screencapture", "-x"]  # -x suppresses sound
    if mode == "window":
        cmd.append("-w")
    elif mode == "region":
        cmd.append("-i")
    if display is not None:
        cmd.extend(["-D", str(display)])
    cmd.append(output)
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return {"error": f"screencapture failed: {result.stderr.strip()}"}
    if not os.path.exists(output):
        return {"error": "Screenshot file was not created (capture may have been cancelled)"}
    size = os.path.getsize(output)
    return {"path": output, "size_bytes": size}

if __name__ == "__main__":
    output = sys.argv[1] if len(sys.argv) > 1 else "/tmp/screenshot.jpg"
    mode = sys.argv[2] if len(sys.argv) > 2 else "full"
    display = int(sys.argv[3]) if len(sys.argv) > 3 else None
    result = screenshot(output, mode, display)
    print(json.dumps(result))
