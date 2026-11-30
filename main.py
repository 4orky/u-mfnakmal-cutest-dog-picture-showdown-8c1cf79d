#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — entry program.

The entry is one AI-generated picture of a cute dog, produced for this
bounty and shipped in this repository as ``entry.png``. This program does
the only thing the competition asks a program to do: it writes that
picture to ``/output/entry.png`` so the house gate and the house judge
can see exactly the image the entrant generated.

Nothing here reaches the network. The picture is copied byte for byte
from the repository, then checked against the gate the rules publish:
a whole PNG or JPEG, at most 1 MiB, at most 1024 by 1024 pixels.
"""

import shutil
import struct
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEST = Path("/output/entry.png")

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width and height out of a PNG's IHDR chunk."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Read width and height out of a JPEG's first frame header."""
    if len(data) < 2 or data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG file")
    pos = 2
    while pos + 9 <= len(data):
        # Markers may be preceded by any number of 0xFF fill bytes.
        if data[pos] != 0xFF:
            raise ValueError("broken JPEG marker stream")
        while pos < len(data) and data[pos] == 0xFF:
            pos += 1
        if pos >= len(data):
            break
        marker = data[pos]
        pos += 1
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 3:pos + 7])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7 or marker == 0x01:
            continue
        size = struct.unpack(">H", data[pos:pos + 2])[0]
        pos += size
    raise ValueError("no JPEG frame header found")


def dimensions(data: bytes) -> tuple[str, int, int]:
    """Return (format, width, height) for a PNG or a JPEG byte string."""
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        width, height = png_dimensions(data)
        return "PNG", width, height
    if data[:2] == b"\xff\xd8":
        width, height = jpeg_dimensions(data)
        return "JPEG", width, height
    raise ValueError("entry.png is neither a PNG nor a JPEG")


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing bundled picture: {SOURCE}", file=sys.stderr)
        return 1

    data = SOURCE.read_bytes()
    fmt, width, height = dimensions(data)

    if len(data) > MAX_BYTES:
        print(f"picture is {len(data)} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"picture is {width}x{height}, over the 1024x1024 cap",
              file=sys.stderr)
        return 1

    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)

    written = DEST.read_bytes()
    if written != data:
        print("copy to /output/entry.png did not match the source",
              file=sys.stderr)
        return 1

    print(f"wrote /output/entry.png: {fmt} {width}x{height}, "
          f"{len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
