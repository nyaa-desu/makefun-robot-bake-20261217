#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

A tiny, earnest kitchen robot, dusted head-to-toe in flour and wearing an
askew chef hat and oven mitts, beams with pride while holding up a
hilariously lopsided sourdough loaf -- one side a huge bulging dome, the
other a sad flat pancake, leaning like the Tower of Pisa. Warm kitchen,
one clear focal character, no text, no logos.

Writes the bundled 1024x1024 artwork (robot-baker.png, shipped beside
this file) to <output>/entry.png. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable when set, otherwise /output.
Standard library only, no network, deterministic: the exact same bytes
are written on every run.
"""

import os
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB gate


def validate_png(data: bytes) -> None:
    """Sanity-check the bundled artwork before writing it out."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("bundled artwork is not a PNG")
    # First chunk must be IHDR: 4-byte length, b"IHDR", then width/height.
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("bundled PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "robot-baker.png"
    data = source.read_bytes()
    validate_png(data)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    target.write_bytes(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
