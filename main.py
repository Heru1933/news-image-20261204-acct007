#!/usr/bin/env python3
"""Entry point for the news-image-20261204 submission.

The artwork is the pre-rendered file ``entry.png`` that ships in this
repository: a single 1024x1024 newspaper-style image summing up
Friday 4 December 2026 in 42 stories.  This script only copies that
file into the output directory the grader provides, so the graded
artifact is exactly the image in the repo.

Standard library only.  Nothing is written inside the repository:
the output goes to ``MAKEFUN_OUTPUT_DIR`` when set, otherwise to a
sibling folder outside the repo.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing from repo", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(here), "acct007-output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    if os.path.getsize(dest) != os.path.getsize(src):
        print("copied file size mismatch", file=sys.stderr)
        return 1
    print("wrote", dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
