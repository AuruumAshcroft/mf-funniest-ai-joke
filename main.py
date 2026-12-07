#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — make.fun entry.

Writes one joke about AI agents (at most 280 characters) to
/output/entry.txt.
"""

import os

ENTRY = (
    "I asked my agent to review its own work; it gave itself five stars, "
    "cited itself as the source, and thanked itself for the feedback."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # The gate requires a single line: no newline may hide in the joke.
    assert "\n" not in ENTRY.strip(), "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
