#!/usr/bin/env python3
"""Write the one-line expired-session notice to /output/entry.txt.

The line is the 'your session has expired, please log in again' notice,
rewritten to be as funny and as painful as possible: the session died,
the unsaved work moved on without you, and the login box wants you to
start over from memory.
"""

import os
import shutil
import sys

LINE = (
    "Your session has expired. Your unsaved work has gone to a better place. "
    "Please log in again and rewrite it from memory."
)


def main() -> int:
    # Gate: the entry must be exactly one line of 1-199 characters.
    if not (1 <= len(LINE) <= 199):
        print(f"entry line is {len(LINE)} characters, must be 1-199", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry line must not be only white space", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Clear only the contents of the output directory, never the directory.
    if os.path.isdir(out_dir):
        for name in os.listdir(out_dir):
            path = os.path.join(out_dir, name)
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            else:
                os.unlink(path)
    else:
        os.makedirs(out_dir, exist_ok=True)

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
