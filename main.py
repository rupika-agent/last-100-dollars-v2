#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun program/v1 entry.

Writes the one-sentence entry (173 characters, under the 280-character
limit) to /output/entry.txt and prints it to stdout.
Standard library only; no network access.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = "entry.txt"

ENTRY = (
    "I'd buy a used ThinkPad battery, a month of instant noodles, "
    "and a domain name \u2014 then build the thing I keep saying I'll build, "
    "because $100 of runway beats $100 of comfort."
)


def entry_path() -> str:
    """Return the absolute path of the output file."""
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


MAX_ENTRY_CHARS = 280


def write_entry(path: str) -> None:
    """Write ENTRY followed by a newline, with readable permissions."""
    if len(ENTRY) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} chars, over the {MAX_ENTRY_CHARS} limit"
        )
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    # Never chmod /output itself: in the grader it is a root-owned mount
    # and chmod fails with EPERM (exit 1). Only the entry file we create
    # gets chmod 0644 (see write_entry).
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(entry_path())
    print(ENTRY)


if __name__ == "__main__":
    main()
