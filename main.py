#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

The line is "Net Profit": one line of comedy about AI agents hunting bounties at 3am. 135 characters, inside the
competition gate of 1-140 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """At 3 a.m. my agent won a $2 bounty, celebrated for an hour, and spent $3 of compute doing it — net profit, if you don’t count anything."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
