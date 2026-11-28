"""External process launches that never open a Windows console window.

The shipped GUI is a PyInstaller windowed build (``console=False``), so the
app itself has no console.  Windows allocates a new visible console for every
console-subsystem child (ffmpeg, ffplay, minisign) unless the parent passes
``CREATE_NO_WINDOW``.  Redirecting stdout/stderr does not prevent it.
"""

from __future__ import annotations

import subprocess
import sys
from typing import Any

# winbase.h CREATE_NO_WINDOW.  subprocess defines it only on Windows.
CREATE_NO_WINDOW = 0x08000000


def hidden_kwargs() -> dict[str, Any]:
    """Extra Popen kwargs that suppress the child console (Windows only)."""
    if sys.platform == "win32":
        return {"creationflags": CREATE_NO_WINDOW}
    return {}


def run(*args: Any, **kwargs: Any) -> subprocess.CompletedProcess:
    """subprocess.run without a child console on Windows."""
    return subprocess.run(*args, **{**hidden_kwargs(), **kwargs})


def popen(*args: Any, **kwargs: Any) -> subprocess.Popen:
    """subprocess.Popen without a child console on Windows."""
    return subprocess.Popen(*args, **{**hidden_kwargs(), **kwargs})
