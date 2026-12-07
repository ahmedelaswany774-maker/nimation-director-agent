"""Optional local rendering-runtime discovery."""
from __future__ import annotations

import os
import shutil


def discover_runtime() -> dict[str, dict[str, str | bool]]:
    """Report whether optional tools are installed; never downloads or launches them."""
    blender = os.getenv("BLENDER_BIN", "blender")
    ffmpeg = os.getenv("FFMPEG_BIN", "ffmpeg")
    return {
        "blender": {"available": shutil.which(blender) is not None, "command": blender},
        "ffmpeg": {"available": shutil.which(ffmpeg) is not None, "command": ffmpeg},
    }
