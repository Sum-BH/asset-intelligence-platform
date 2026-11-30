"""Self-stamping helpers for measured-result artifacts.

Any script/notebook that writes a JSON result to data/processed/ for
NUMBERS.md to later report should stamp it with these, so the commit and
device a figure was actually measured under travels with the artifact
instead of being re-guessed or hardcoded wherever it's reported.
"""

from __future__ import annotations

import subprocess

from aip_core.config import REPO_ROOT


def git_commit() -> str:
    """Short hash of the commit checked out right now, or 'unknown' if
    git isn't available / this isn't a git checkout -- never raises."""
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=REPO_ROOT, capture_output=True, text=True, timeout=5, check=True,
        )
        return out.stdout.strip() or "unknown"
    except Exception:
        return "unknown"


def device() -> str:
    """'GPU, <name> via WSL2 CUDA passthrough' if torch sees a CUDA device,
    else 'CPU, WSL2 Ubuntu on desktop' -- this program's two real device
    strings so far. Never raises if torch isn't installed.

    Reports GPU *availability* in this environment, not whether the
    calling code actually used one -- only call this from code that itself
    runs on whatever device it reports (e.g. a torch model moved via
    `.to(dev)`). A caller that only ever fits CPU-bound estimators
    (sklearn, etc.) should hardcode "CPU, ..." directly instead of calling
    this, even if torch happens to be installed in the same environment
    for some other notebook's sake. (Found as a real mislabeling bug,
    2026-11-30: scripts/run_phase1_pipeline.py -- sklearn-only -- called
    this and wrongly reported "GPU" once torch was installed for NB04.)
    """
    try:
        import torch

        if torch.cuda.is_available():
            return f"GPU, {torch.cuda.get_device_name(0)} via WSL2 CUDA passthrough"
    except Exception:
        pass
    return "CPU, WSL2 Ubuntu on desktop"
