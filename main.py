"""Perfectly Level: a tiny robot and its lopsided sourdough.

The artwork ships pre-rendered as entry.png beside this file: a tiny
earnest kitchen robot, flour-dusted with a handprint on its cheek,
leans hard one way while proudly holding a hilariously lopsided
sourdough loaf that leans the other. A wooden sign insists the
result is PERFECTLY LEVEL.

Standard library only: validate the bundled PNG and copy its bytes
to the grader output. No Pillow, no network, no randomness.
"""

import os
import struct

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def bundled_image_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png"), "rb") as handle:
        data = handle.read()
    assert data[:8] == PNG_SIGNATURE, "bundled entry.png is not a PNG"
    assert 0 < len(data) <= MAX_BYTES, "bundled entry.png breaks size cap"
    # IHDR is the first chunk: width/height are big-endian uint32
    # at byte offsets 16 and 20.
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (EXPECTED_WIDTH, EXPECTED_HEIGHT), (
        "bundled entry.png is %dx%d, expected %dx%d"
        % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
    )
    return data


def output_path():
    if os.environ.get("OUTPUT_PATH"):
        return os.environ["OUTPUT_PATH"]
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if os.environ.get(variable):
            return os.path.join(os.environ[variable], "entry.png")
    return os.path.join("/output", "entry.png")


def main():
    data = bundled_image_bytes()
    destination = output_path()
    parent = os.path.dirname(destination)
    if parent:
        try:
            os.makedirs(parent, exist_ok=True)
        except OSError:
            pass
    with open(destination, "wb") as handle:
        handle.write(data)
    os.chmod(destination, 0o644)
    # Read back: a short or truncated write must fail loudly here
    # rather than hand the grader a broken picture.
    with open(destination, "rb") as handle:
        assert handle.read() == data, "output bytes differ from entry.png"
    print("wrote %s (%d bytes)" % (destination, len(data)))


if __name__ == "__main__":
    main()
