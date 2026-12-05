#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry: one committed Bitcoin price call.

Writes the entry line to /output/entry.txt (or ./output/entry.txt
when /output is not writable, e.g. a local run).
"""

import os

ENTRY = "BTC reclaims $46,500 by Sunday: the $42.5k low held after a 28% flush from $59.5k, and $46.5k is the 23.6% Fib retracement of that drop."


def main():
    # The sealed scorer accepts 1-160 UTF-8 chars; enforce the gate here
    # so a bad entry fails loudly instead of scoring 0.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip(), "entry violates the 1-160 char gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
