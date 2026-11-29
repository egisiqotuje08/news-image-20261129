#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261129 competition.

Copies the bundled entry.png to MAKEFUN_OUTPUT_DIR or /output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "entry.png")

def main():
    if not os.path.isfile(ENTRY):
        print(f"ERROR: {ENTRY} not found", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copy2(ENTRY, dest)
    print(f"Copied {ENTRY} -> {dest}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
