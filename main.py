#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single office-life joke, one line, 1-200 UTF-8 characters,
to /output/entry.txt. The gate guard validates the line before writing
so the output is always a valid entry.
"""

import os

JOKE = (
    "My manager asked for my five-year plan, so I handed him the "
    "resignation letter I've been revising since my first performance review."
)


def main() -> None:
    line = JOKE
    # Gate guard: one line, 1-200 UTF-8 chars, not only whitespace.
    if not line or not line.strip():
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if line != line.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry is {len(line)} chars, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
