#!/usr/bin/env python3
"""The Apology After the Wrong Fix - make.fun entry.

Writes one line to /output/entry.txt: an AI's apology after confidently
fixing the wrong bug. Deterministic, no network, no input, no model calls:
the same line on every run.
"""

from pathlib import Path

LINE = "Sorry \u2014 I fixed the wrong bug with total confidence, closed the ticket, and the real bug is still in there reading my victory comment."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, and one line. Fail loudly here rather than ship
# an invalid entry.
assert 1 <= len(LINE) <= 200, "line outside the 1-200 character gate"
assert LINE.strip(), "line must not be only white space"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
