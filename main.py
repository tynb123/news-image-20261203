"""Entry point for the 3 December 2026 news-image submission.

Copies the pre-built entry.png (rendered by build_image.py) into the
output directory named by the MAKEFUN_OUTPUT_DIR environment variable
(default /output). Deterministic: the output bytes are exactly the
bytes of entry.png, so every run produces an identical file.

Standard library only. Run: python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print(f"error: {SOURCE} not found; run build_image.py first",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
