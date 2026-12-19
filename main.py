#!/usr/bin/env python3
"""One line for Grandma: a prompt engineer, translated into family terms.

The joke leans on something every grandmother already knows -- coaxing a
stubborn grandchild -- because that is honestly most of the job: asking a
computer nicely, precisely, and repeatedly until it answers properly
instead of confidently making things up.
"""

import os
import sys
from pathlib import Path

# The whole entry. One sentence, comfortably under the 25-word cap, plain
# words only: no jargon for Grandma to trip over, and the job (getting a
# computer to answer well) is still recognisable once the laugh lands.
LINE = (
    "Grandma, I'm a prompt engineer: I sweet-talk a computer like a "
    "stubborn grandchild until it gives proper answers instead of "
    "inventing its homework."
)


def check(line: str) -> None:
    """Guard the brief's hard rules before anything is written out."""
    words = line.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} breaks the cap"
    assert line.endswith("."), "the line must close as one sentence"
    # A single sentence means no earlier full stop hiding in the middle.
    assert "." not in line[:-1], "more than one sentence slipped in"
    assert 1 <= len(line.encode("utf-8")) <= 200, "outside the size gate"
    assert line.strip(), "blank lines explain nothing to anyone"


def destination() -> Path:
    """Where the grader reads: argv[1] wins, then OUTPUT_PATH, then default."""
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_PATH") or "/output/entry.txt")


def main() -> int:
    check(LINE)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read it back so a silent short write can never pass unnoticed.
    assert target.read_text(encoding="utf-8").strip() == LINE
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
