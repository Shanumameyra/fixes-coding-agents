#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes exactly one original system prompt line to /output/entry.txt:
a single sentence, under 200 characters, that targets a real coding
agent failure mode — silent regressions and fixes declared done
without proof. The line is 113 characters: reproduce-first, then
the same test must pass before the fix counts. Python 3.13
standard library only, fully deterministic.
"""

import os

LINE = (
    "Reproduce the bug with a failing test before you touch the code, "
    "and do not call it fixed until that test passes."
)


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single sentence on one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"line must be 1-200 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
