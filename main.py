#!/usr/bin/env python3
"""news-image-20261128 entrypoint: copy the pre-rendered entry.png to the output dir.

Standard library only. The image is pre-rendered (see render.py, run at build
time), so the sandbox run is deterministic: two runs write byte-identical
files. No network, no rendering at run time.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Determinism + size cap: the shipped entry.png is a fixed pre-rendered
    # asset, so every run copies the same bytes; reject it if it ever grew
    # past the competition cap of 1 MiB (1048576 bytes).
    size = os.path.getsize(dst)
    assert size <= 1048576, f"entry.png too large: {size} bytes"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
