#!/usr/bin/env python3
"""One-line late-for-work excuse entry.

Writes a single excuse (1-120 characters) to entry.txt in the output
directory the harness provides, or /output by default.
"""

import os
import sys

EXCUSE = "Sorry I'm late \u2014 the lift stalled for twenty minutes with a man rehearsing his wedding vows to a parrot."


def main() -> int:
    if not 1 <= len(EXCUSE) <= 120:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, must be 1-120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
