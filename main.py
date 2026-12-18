#!/usr/bin/env python3
"""Copy the finished artwork to the output path after sanity checks."""

import os, shutil, struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "artwork.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_EDGE = 1024
MAX_BYTES = 1024 * 1024

def check_png(path: Path) -> None:
    data = path.read_bytes()
    assert 0 < len(data) <= MAX_BYTES, "artwork must fit within 1 MiB"
    assert data[:8] == PNG_SIGNATURE, "artwork is missing the PNG signature"
    assert data[12:16] == b"IHDR", "first PNG chunk must be IHDR"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (EXPECTED_EDGE, EXPECTED_EDGE), "need 1024x1024"

def destination() -> Path:
    override = os.environ.get("OUTPUT")
    if override:
        candidate = Path(override)
        return candidate if candidate.suffix == ".png" else candidate / "entry.png"
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.png"

def copy_artwork(target: Path) -> None:
    """Copy byte for byte: re-encoding could shift colours or metadata,
    and the checked file is exactly the file that should ship."""
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    target.chmod(0o644)

def main() -> None:
    check_png(SOURCE)
    copy_artwork(destination())

if __name__ == "__main__":
    main()
