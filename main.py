#!/usr/bin/env python3
"""Write the innocent-cat picture to the output directory.

The picture ships in this repository as entry.png. It is a
1024x1024 JPEG, which the bounty gate accepts next to PNG.
Before copying, this program checks the gate itself: the file
must be a whole PNG or JPEG, at most 1 MiB, and at most
1024x1024 pixels. Dimensions are read from the image header
with the standard library only, so the check runs anywhere.
The copy lands at /output/entry.png, or at
$MAKEFUN_OUTPUT_DIR/entry.png when that variable is set, and
every run writes the same bytes.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8\xff"
BYTE_CAP = 1024 * 1024
SIDE_CAP = 1024


def png_size(data):
    """Width and height from the PNG IHDR chunk."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    return struct.unpack(">II", data[16:24])


def jpeg_size(data):
    """Width and height from the first JPEG start-of-frame."""
    offset = 2
    while offset + 9 < len(data):
        if data[offset] != 0xFF:
            raise ValueError("entry.png has broken JPEG markers")
        marker = data[offset + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(
                ">HH", data[offset + 5:offset + 9])
            return width, height
        segment = struct.unpack(">H", data[offset + 2:offset + 4])[0]
        offset += 2 + segment
    raise ValueError("entry.png has no JPEG start-of-frame")


def check_gate(data):
    """Return (width, height) or raise when the gate fails."""
    if len(data) > BYTE_CAP:
        raise ValueError(
            f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if data.startswith(PNG_SIGNATURE):
        width, height = png_size(data)
    elif data.startswith(JPEG_SIGNATURE):
        width, height = jpeg_size(data)
    else:
        raise ValueError("entry.png is neither PNG nor JPEG")
    if width > SIDE_CAP or height > SIDE_CAP:
        raise ValueError(
            f"entry.png is {width}x{height}, over 1024x1024")
    if width != height:
        raise ValueError(
            f"entry.png is {width}x{height}, not square")
    return width, height


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    width, height = check_gate(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"entry.png {width}x{height} {len(data)} bytes -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
