#!/usr/bin/env python3
"""news-image-20261205 entry: writes the baked image to the output dir.

The image (entry.png, in this repo) sums up the world news of Saturday
5 December 2026 in one broadsheet: 29 stories, 6 continents, 11 regions,
drawn at build time with original artwork. This program only copies it to
the grader's output directory, so both runs write identical bytes.
Standard library only; no network; deterministic.
"""
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f_in:
        data = f_in.read()
    with open(dst, "wb") as f_out:
        f_out.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
