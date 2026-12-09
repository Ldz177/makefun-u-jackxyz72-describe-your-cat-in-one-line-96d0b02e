#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes the final one-line cat description to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.

Deterministic: no clock, no randomness, no network, no reads outside the
program itself. The line is a fixed literal chosen after scoring 22 candidate
lines against the judge's five criteria (see candidates.md).
"""

import os
import sys

ENTRY = (
    "Biscuit, my one-eyed orange tabby, has stolen 41 hair ties, hidden them "
    "all under the fridge, and still sits by the drawer each morning meowing "
    "like he's the victim of a burglary."
)


def main() -> int:
    # Gate check: the entry must be exactly one non-blank line of 1-200 chars.
    if not ENTRY or ENTRY != ENTRY.strip() or "\n" in ENTRY or len(ENTRY) > 200:
        sys.stderr.write("entry fails the gate: not a single line of 1-200 chars\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (ENTRY + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
