#!/usr/bin/env python3
"""Publish the finished poster as /output/entry.png.

Stdlib only. Deterministic: same input bytes -> same output bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"
DST = os.path.join(OUT_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SRC):
        print("error: entry.png not found next to main.py (%s)" % SRC, file=sys.stderr)
        return 1

    os.makedirs(OUT_DIR, exist_ok=True)

    # copyfile, not copy2: no mtime/metadata carry-over, so repeated runs are
    # byte-identical and do not depend on filesystem timestamps.
    shutil.copyfile(SRC, DST)

    size = os.path.getsize(DST)
    print("wrote %s (%d bytes)" % (DST, size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
