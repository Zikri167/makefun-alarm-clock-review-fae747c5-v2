#!/usr/bin/env python3
"""Write a one-line alarm clock review to /output/entry.txt.

Deterministic and offline: standard library only, no input, no network.
Falls back to entry.txt beside this file when /output is not writable.
"""

import os
import sys

# The review: every snooze press borrows nine more minutes of sleep,
# the interest is paid in beeps, and collection day is 6:39 sharp.
REVIEW = (
    "Five stars: it lends me nine minutes' sleep, charges interest "
    "in beeps, then forecloses at 6:39 sharp."
)


def main() -> int:
    text = REVIEW.strip()
    assert "\n" not in text, "review must be a single line"
    assert 1 <= len(text) <= 140, f"review must be 1-140 chars, got {len(text)}"

    here = os.path.dirname(os.path.abspath(__file__))
    candidates = ["/output/entry.txt", os.path.join(here, "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            written = path
            break
        except OSError:
            continue
    if written is None:
        print("could not write entry.txt anywhere", file=sys.stderr)
        return 1

    print(text)
    print(f"({len(text)} chars, written to {written})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
