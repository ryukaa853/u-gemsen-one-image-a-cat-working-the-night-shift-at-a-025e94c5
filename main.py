#!/usr/bin/env python3
"""One Image: A Cat Working the Night Shift at a Convenience Store.

Writes the entry picture (1024x1024 PNG, under 1 MiB) to
$MAKEFUN_OUTPUT_DIR/entry.png, defaulting to /output/entry.png.

The artwork was generated for this bounty with an image model from a
brief written for it: a tiny orange tabby in an oversized teal uniform
vest with a name tag, deadpan half-asleep expression, one paw on the
glowing red barcode scanner and the other holding a drink can almost
as big as itself, behind the checkout counter at 3 a.m. (wall clock),
while a yawning customer in pajamas and bunny slippers waits holding a
single banana; snack shelves, a drink fridge, the till, and the dark
blue night outside complete the store. One comic idea, readable at a
glance: the smallest employee runs the whole store, and has clearly
done this job for years.

The generated picture is shipped as night-shift.png (palette-optimised
to stay under the 1 MiB gate) and copied byte-for-byte, so every run
writes identical output. No network, no randomness.
"""
import os
import shutil
import sys


def find_asset():
    """Locate night-shift.png beside this file, else in the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    for base in (here, os.getcwd()):
        asset = os.path.join(base, "night-shift.png")
        if os.path.exists(asset):
            return asset
    raise FileNotFoundError("night-shift.png not found beside main.py")


def main():
    asset = find_asset()
    # Gate guard: the shipped picture must stay a PNG under 1 MiB.
    with open(asset, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n" or os.path.getsize(asset) > 1048576:
        raise ValueError("night-shift.png fails the PNG / 1 MiB gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(asset, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    sys.exit(main())
