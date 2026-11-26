#!/usr/bin/env python3
"""The Self-Checkout Is Judging You.

Writes one funny remark, in the voice of a smug, judgmental
self-checkout machine, to /output/entry.txt.

Standard library only; deterministic: the same remark every run.
"""

import os
import sys

REMARK = (
    "Twelve yoghurts, no spoon, and a bag of salad you're never opening. "
    "Your future expires Friday - I checked."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REMARK)
    return 0


if __name__ == "__main__":
    sys.exit(main())
