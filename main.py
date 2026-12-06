#!/usr/bin/env python3
"""Copy the bundled short story to the entry output file.

The story text lives in text.txt next to this script. This program copies
it to entry.txt in the output directory, resolved in this order:
MAKEFUN_OUTPUT_DIR, /output, then the directory holding this script.
When source and destination are the same file the copy is skipped.
"""
import os
import shutil
import sys


def resolve_output_dir():
    # The grader sets MAKEFUN_OUTPUT_DIR; otherwise prefer /output and
    # fall back to the script directory when /output cannot be created.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        return os.path.dirname(os.path.abspath(__file__))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "text.txt")
    out_dir = resolve_output_dir()
    dst = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
