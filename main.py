"""main.py – copy entry.jpg to the make.fun output directory.

When run, copies the local entry.jpg to the directory specified by the
MAKEFUN_OUTPUT_DIR environment variable.  Falls back to /output/entry.jpg if
the variable is not set but /output exists and is writable, and finally to
./entry-out.jpg otherwise.  Creates any missing directories and handles
read-only source files by reading bytes and writing a fresh file.
"""

import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")


def _ensure_dir(path: str) -> None:
    """Create parent directories for *path* if they don't exist."""
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)


def _copy_to(dest: str) -> str:
    """Copy entry.jpg to *dest*, handling read-only sources.

    The source is opened in binary mode; any file attributes (including
    read-only) are discarded because we write a fresh file.
    """
    # Read bytes from source (handles read-only source gracefully)
    with open(SOURCE, "rb") as f:
        data = f.read()
    # Ensure destination directory exists
    _ensure_dir(dest)
    # Write fresh bytes to destination
    with open(dest, "wb") as f:
        f.write(data)
    return dest


def main() -> None:
    # 1️⃣  MAKEFUN_OUTPUT_DIR takes precedence
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        dest = os.path.join(out_dir, "entry.jpg")
        if not os.path.isdir(out_dir):
            os.makedirs(out_dir, exist_ok=True)
        path = _copy_to(dest)
        print(path)
        return

    # 2️⃣  Fall back to /output/entry.jpg if /output is writable
    fallback = "/output/entry.jpg"
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        path = _copy_to(fallback)
        print(path)
        return

    # 3️⃣  Final fallback to ./entry-out.jpg
    dest = "./entry-out.jpg"
    path = _copy_to(dest)
    print(path)


if __name__ == "__main__":
    main()