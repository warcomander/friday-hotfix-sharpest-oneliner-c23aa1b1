#!/usr/bin/env python3
"""Emit the winning one-line commit message for a Friday 5 PM hotfix.

The program holds a single carefully worded commit subject, checks that it
meets the entry rules, and writes it byte-for-byte to ``entry.txt`` inside
the chosen output directory. It uses only the Python standard library. The
output file carries the line alone, with no trailing newline, so the bytes
on disk are exactly the commit subject itself.
"""

import os
import sys

COMMIT_LINE = "fix: Friday 5 PM deploy broke checkout; reverted before the weekend noticed"

MAX_LENGTH = 200


def resolve_output_dir(argv):
    """Pick the output directory: --out-dir wins, then MAKEFUN_OUTPUT_DIR."""
    if "--out-dir" in argv:
        index = argv.index("--out-dir")
        if index + 1 >= len(argv):
            raise SystemExit("error: --out-dir needs a value")
        return argv[index + 1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def validate(line):
    """Check the commit line against the entry rules."""
    if not line:
        raise ValueError("commit line is empty")
    if line != line.strip():
        raise ValueError("commit line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("commit line must be a single line")
    if len(line) < 1 or len(line) > MAX_LENGTH:
        raise ValueError("commit line must be 1-200 characters long")


def main(argv):
    validate(COMMIT_LINE)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(COMMIT_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
