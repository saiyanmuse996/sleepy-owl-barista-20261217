"""First latte of the morning: a sleepy owl, a heart leaning sideways."""

import os
import shutil
import struct

CAFE_DIR = os.path.dirname(os.path.abspath(__file__))
OWL_PICTURE = os.path.join(CAFE_DIR, "owl.png")


def verify_mug(path):
    """The gate wants a whole 1024x1024 PNG or JPEG under one mebibyte."""
    byte_count = os.path.getsize(path)
    if not 0 < byte_count <= 1_048_576:
        raise ValueError(f"picture weighs {byte_count} bytes, too much")
    with open(path, "rb") as picture:
        header = picture.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bundled picture is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"picture is {width}x{height}, not square enough")
    return byte_count


def cafe_counter():
    """Prefer the sandbox /output; fall back beside the program."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.owl-probe"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("steamed")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def pour():
    expected = verify_mug(OWL_PICTURE)
    destination = os.path.join(cafe_counter(), "entry.png")
    shutil.copyfile(OWL_PICTURE, destination)
    poured = verify_mug(destination)
    assert poured == expected
    return destination, poured


if __name__ == "__main__":
    where, size = pour()
    # One eye half-shut, feathers ruffled, heart leaning: first pour done.
    print(where, size, "bytes: crooked heart, sleepy barista, served")
