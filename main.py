"""make.fun contest entry: copies the accompanying entry.jpg to an output path.

Environment variables:
  MAKEFUN_OUTPUT_DIR  - output directory (overrides default /output)
  MAKEFUN_SOURCE_FILE - source file name (default: entry.jpg)

Behavior:
  1. Reads entry.jpg from the same directory as main.py (bytes, to handle read-only sources).
  2. Determines output dir: MAKEFUN_OUTPUT_DIR if set, else /output if writable, else ./entry-out.jpg.
  3. Creates the output directory if needed.
  4. Writes the image bytes to the output path.
  5. Prints the output path.
"""
import os
import sys

WORK_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(WORK_DIR, "entry.jpg")

# Read source bytes (handles read-only source files by just reading bytes)
try:
    with open(SOURCE_PATH, "rb") as f:
        data = f.read()
except FileNotFoundError:
    print(f"ERROR: source file {SOURCE_PATH} not found", file=sys.stderr)
    sys.exit(1)

# Determine output directory
makefun_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if makefun_output_dir:
    out_dir = makefun_output_dir
elif os.path.isdir("/output") and os.access("/output", os.W_OK):
    out_dir = "/output"
else:
    out_dir = os.path.join(WORK_DIR, "entry-out.jpg")

# Create output directory if needed
os.makedirs(out_dir, exist_ok=True)

out_path = os.path.join(out_dir, "entry.jpg")
with open(out_path, "wb") as f:
    f.write(data)

print(out_path)