#!/usr/bin/env python3
"""News-image entry for make.fun bounty news-image-20261128.

The entry image is entry.png beside this file: a 1024x1024 PNG
summarising the world news of Saturday 28 November 2026 in six
stories. This program copies it to the output directory, using
only the Python standard library, with no network access.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the grader the output directory is /output.
"""
import os
import shutil
import struct
import sys
from pathlib import Path


def check_png(path):
    """Return a list of gate-limit warnings for entry.png, else []."""
    data = path.read_bytes()
    problems = []
    if len(data) > 1048576:
        problems.append(f"picture cap: entry.png is {len(data)} bytes (max 1048576)")
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        problems.append("picture: entry.png is not a PNG")
        return problems
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        problems.append(f"picture cap: entry.png is {width}x{height} pixels (max 1024x1024)")
    return problems


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    for problem in check_png(src):
        print(problem, file=sys.stderr)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(f"copied {src.name} ({src.stat().st_size} bytes) to {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
