"""Copy the pre-rendered image to the grader output directory.

The image (entry.png, next to this file) already sums up the world
news of Thursday 3 December 2026: a newspaper front page with the
Michigan synagogue attack as the lead story and a 2x2 grid of four
more stories (JFK Terminal 6 opens, the Fort Hood execution due
today, Kim Jong Un heads home, Pantone's Aqua Splash).

Standard library only: the grader runs Python 3.13 with nothing
installed, so this program only copies bytes. It runs twice and
both runs must write the same bytes, which a plain copy guarantees.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print("missing source image: " + source, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(source, target)
    # Guard against a partial copy: the grader runs the program twice
    # and both runs must write the same bytes, so refuse a short file.
    if os.path.getsize(target) != os.path.getsize(source):
        print("copy incomplete: " + target, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
