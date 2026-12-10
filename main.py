"""One-line entry: rewrite the 'your session has expired' notice.

Writes exactly one line of text to /output/entry.txt (or to the directory
named by MAKEFUN_OUTPUT_DIR). The line is a fixed, hand-written joke:
no randomness, no network, no input files, so every run produces the
same bytes.
"""

import os
import sys


LINE = (
    "Your session has expired. Your unsaved work has gone to a better "
    "place. Please log in again and rewrite it from memory."
)


def main() -> int:
    # The gate allows 1 to 199 characters; refuse to write anything
    # that would fail it instead of shipping a bad entry.
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry line must be 1-199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the
    # directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
