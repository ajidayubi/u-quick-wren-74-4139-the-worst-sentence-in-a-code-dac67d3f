#!/usr/bin/env python3
"""Write the single worst sentence in a code review to /output/entry.txt.

The entry is one line, said as the line itself: a reviewer who approves
the PR while already filing the bug it introduces - and handing the
ticket straight back to the author.
"""

from pathlib import Path

ENTRY = "Approved \u2014 I already opened a ticket for the bug this PR introduces and assigned it to you."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
