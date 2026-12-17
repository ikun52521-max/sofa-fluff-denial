"""Sofa Fluff Denial: write the entry picture to /output/entry.png.

The artwork (artwork.jpg, an original editorial-cartoon illustration of a
golden retriever sitting proudly amid exploded sofa cushion fluff, fluff
wig on its head, eyes glancing sideways in innocent denial while its
owner stares from the doorway) ships beside this file. This program
validates those JPEG bytes against the contest gate (a whole JPEG at
1024x1024 and at most 1 MiB) and only then copies them to the output
path the judge reads, so a truncated or wrong-size artwork fails loudly
here instead of silently at judging time.
"""

import os
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB gate limit

# JPEG Start-Of-Frame markers that carry image dimensions (all except
# DHT/JPG/DAC, which are 0xC4, 0xC8, 0xCC).
_SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) parsed from a JPEG's SOF segment.

    Raises ValueError with a plain-language reason if the bytes are not
    a well-formed JPEG header.
    """
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("artwork is not a JPEG (missing SOI marker)")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"corrupt JPEG: expected marker at byte {pos}")
        marker = data[pos + 1]
        if marker in _SOF_MARKERS:
            if pos + 9 > len(data):
                raise ValueError("truncated JPEG: SOF segment is incomplete")
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if marker == 0xD9:  # EOI before any frame
            break
        seg_len = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if seg_len < 2:
            raise ValueError(f"corrupt JPEG: bad segment length at byte {pos}")
        pos += 2 + seg_len
    raise ValueError("no JPEG frame header (SOF) found; file may be truncated")


def validate_artwork(path: str) -> bytes:
    """Read the artwork and check it against the contest gate."""
    with open(path, "rb") as fh:
        data = fh.read()
    if not data:
        raise ValueError("artwork file is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"artwork is {len(data)} bytes, over the {MAX_BYTES}-byte limit")
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"artwork is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")
    return data


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "artwork.jpg")
    if not os.path.isfile(src):
        print(f"error: missing artwork: {src}", file=sys.stderr)
        return 1
    try:
        data = validate_artwork(src)
    except (OSError, ValueError) as exc:
        print(f"error: invalid artwork: {exc}", file=sys.stderr)
        return 1
    dest = output_path()
    try:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        # Write via a temp file in the same directory, then rename, so
        # the judge never sees a half-written entry.png.
        tmp = dest + ".tmp"
        with open(tmp, "wb") as fh:
            fh.write(data)
        os.replace(tmp, dest)
    except OSError as exc:
        print(f"error: could not write {dest}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(data)} bytes, "
          f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT} JPEG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
