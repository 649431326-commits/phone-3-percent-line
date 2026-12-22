#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest entry.

Writes one original funny sentence, spoken by a phone whose battery
just hit 3%, to /output/entry.txt.
"""

import os

# Candidates considered:
# - "Tell my charger I loved her, and tell your ex I saw everything."
# - "At 3% I have one confession: your 2 a.m. searches haunt me too."
# - "3% left, so I'll be brief: close those 47 tabs and touch grass."
# - "Plugging me in at 1% every night is why we need therapy."
LINE = (
    "I'm at 3% and dying, so confession time: I faked "
    "'low battery' twice just to get a break from you."
)


def validate(line: str) -> str:
    """Return the stripped line, or raise ValueError if it is invalid."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    stripped = line.strip()
    if not 1 <= len(stripped) <= 140:
        raise ValueError(
            f"entry must be 1..140 characters, got {len(stripped)}"
        )
    return stripped


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
