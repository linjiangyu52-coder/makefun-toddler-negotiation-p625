#!/usr/bin/env python3
"""Toddler's One-Line Negotiation.

Prints a single line (at most 120 characters) that a toddler says while
negotiating with a parent: not refusing bedtime outright, just outsourcing
the problem to the one body part that is supposedly still awake, with one
more story as the only known cure.
"""

LINE = (
    "I can't sleep, Mama, my toes are still awake and won't listen to me. "
    "Tell them a story, they only listen to you."
)

MAX_CHARS = 120


def check(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must stay truly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over the {MAX_CHARS} limit")
    if not line.strip():
        raise ValueError("the line is empty")
    return line


def main() -> None:
    print(check(LINE))


if __name__ == "__main__":
    main()
