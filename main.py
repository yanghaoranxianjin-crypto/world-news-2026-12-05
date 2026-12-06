#!/usr/bin/env python3
"""make.fun news-image entry — entry point (Python 3, standard library only
for the copy path; Pillow only for the optional rebuild).

The entry image is entry.png beside this file. The poster itself is composed
by compose.py from news.json + assets/ (see build.md for the full build
transcript). When Pillow is available this program first rebuilds entry.png
from those sources, then copies the image into the output directory
(MAKEFUN_OUTPUT_DIR, default /output) as entry.png — the same pattern as the
kit's starter. Without Pillow it copies the shipped entry.png unchanged, so
the entry works in any sandbox.

Gate limits for this competition: a whole PNG or JPEG of at most 1 MiB and
at most 1024x1024 pixels. Like the starter, this program copies either way
and names any exceeded limit on stderr.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_W = MAX_H = 1024


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        return struct.unpack(">II", head[16:24])
    return None


def main():
    # Optional rebuild: regenerate the poster from sources when possible.
    try:
        import compose  # noqa: F401  (sits beside this file in the repo)

        compose.build()
    except Exception as exc:  # Pillow missing or fonts absent: ship as-is.
        print(f"main.py: rebuild skipped ({exc}); using shipped entry.png", file=sys.stderr)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(ENTRY, dest)

    size = os.path.getsize(ENTRY)
    dims = png_size(ENTRY)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    if dims and (dims[0] > MAX_W or dims[1] > MAX_H):
        problems.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_W}x{MAX_H})")
    if problems:
        print(f"main.py: copied entry.png ({size:,} bytes), but the gate refuses it:", file=sys.stderr)
        for p in problems:
            print("  " + p, file=sys.stderr)
    else:
        print(f"main.py: copied entry.png -> {dest} ({size:,} bytes, {dims[0]}x{dims[1]})")


if __name__ == "__main__":
    main()
