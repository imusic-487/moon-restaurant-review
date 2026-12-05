#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon, as if the
reviewer had just eaten there, to /output/entry.txt.

Python 3.13 standard library only. No network. Deterministic.
"""

import os
import sys

ENTRY = (
    "The room is a crater with the best Earthrise anywhere, "
    "the food is freeze-dried mush, but the bill \u2014 "
    "charged by the kilo at one-sixth gravity \u2014 was less than "
    "a coffee on Earth, so book the window, skip the menu: "
    "four stars for the view."
)


def main() -> int:
    entry = ENTRY
    if not (1 <= len(entry) <= 240):
        print(f"entry is {len(entry)} chars, must be 1-240", file=sys.stderr)
        return 1
    if not entry.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(entry)
    except OSError:
        # Fallback for sandboxes where the output dir is read-only:
        # write next to this script instead.
        here = os.path.dirname(os.path.abspath(__file__))
        fallback_dir = os.path.join(here, "output")
        os.makedirs(fallback_dir, exist_ok=True)
        with open(
            os.path.join(fallback_dir, "entry.txt"),
            "w",
            encoding="utf-8",
            newline="\n",
        ) as f:
            f.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
