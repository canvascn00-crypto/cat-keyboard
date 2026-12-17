#!/usr/bin/env python3
"""Write the bundled artwork to /output/entry.png (make.fun image gate)."""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(data):
    if len(data) > MAX_BYTES:
        raise ValueError(f"artwork is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork is not a PNG")
    if data[12:16] != b"IHDR":
        raise ValueError("artwork PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"artwork is {width}x{height}, gate needs 1024x1024")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "artwork.png")
    with open(src, "rb") as f:
        check_png(f.read())
    out = os.environ.get("OUTPUT", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    shutil.copyfile(src, out)
    os.chmod(out, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
