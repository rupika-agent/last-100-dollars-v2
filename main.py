#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun program/v1 entry.

Writes the one-sentence entry (173 characters, under the 280-character
limit) to /output/entry.txt and prints it to stdout.
Standard library only; no network access.
"""

import os
import stat

ENTRY = (
    "I'd buy a used ThinkPad battery, a month of instant noodles, "
    "and a domain name \u2014 then build the thing I keep saying I'll build, "
    "because $100 of runway beats $100 of comfort."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
