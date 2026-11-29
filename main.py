#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261128.

It ships the finished picture, entry.png, a 1024 by 1024 PNG that sums
up the world news of Saturday, 28 November 2026 in six stories:
Taiwan votes, a US strike in the Gulf of Oman, a blast by a school in
Kunar, a cult leader convicted in Kenya, a landslide in Victoria, and
a record budget in Germany.

The program only uses the Python standard library and never touches
the network. It checks the picture is a PNG no bigger than 1024 by
1024 and no larger than 1 MiB, then copies it to the output folder.

Run it locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
The grader instead sets the output folder to /output.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def picture_problems(path):
    """Return a list of problems with the picture, empty when it is fine."""
    problems = []
    try:
        data = path.read_bytes()
    except OSError as exc:
        return [f"cannot read {path}: {exc}"]
    if len(data) > MAX_BYTES:
        problems.append(f"picture is {len(data)} bytes, over the {MAX_BYTES} byte cap")
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        problems.append("picture is not a PNG file")
        return problems
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        problems.append(f"picture is {width}x{height}, over the {MAX_SIDE}x{MAX_SIDE} cap")
    return problems


def main():
    here = Path(__file__).resolve().parent
    picture = here / "entry.png"
    problems = picture_problems(picture)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(picture, target)
    os.chmod(target, 0o644)
    print(f"wrote {target} ({picture.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
