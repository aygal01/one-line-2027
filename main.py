#!/usr/bin/env python3
"""One Line, 2027.

Writes a single bold sentence predicting Bitcoin, gold and AI in 2027
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR), and prints it to stdout.

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = (
    "In 2027, Bitcoin tops $250,000, gold spends the year pretending "
    "it never heard of it, and AI ghostwrites the apology letters of "
    "every sceptic."
)


def main() -> None:
    # Self-check against the gate: 1-200 characters, a single sentence.
    # The file holds exactly LINE with no trailing newline, so the gate
    # counts precisely len(LINE) characters.
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 200, "line out of gate range"
    assert LINE.count(".") == 1 and LINE.endswith("."), "not one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
