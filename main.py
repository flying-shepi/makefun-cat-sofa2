#!/usr/bin/env python3
"""make.fun contest entry runner.

Copies entry.jpg (located next to this script) to a destination chosen as
follows:
  1. $MAKEFUN_OUTPUT_DIR/entry.jpg if the env var is set
  2. /output/entry.jpg if /output exists and is writable
  3. ./entry-out.jpg otherwise

The output directory is created if it does not exist. The source is read in
binary and written as a fresh file, so read-only source files are handled.
"""

import os
import shutil
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(SCRIPT_DIR, "entry.jpg")


def pick_output_dir() -> str:
    """Return the directory where the copy should be written."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"error: source image not found: {SOURCE}", file=sys.stderr)
        return 1

    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.jpg")

    # Read bytes and write a fresh file; do not rely on source permissions
    # or use copyfile which preserves metadata.
    with open(SOURCE, "rb") as src:
        data = src.read()
    with open(dest, "wb") as dst:
        dst.write(data)

    # Sanity check the copy.
    if os.path.getsize(dest) != len(data):
        print(f"error: size mismatch after copy to {dest}", file=sys.stderr)
        return 1

    print(dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
