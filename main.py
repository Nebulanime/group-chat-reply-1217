"""Write the make.fun bounty entry verbatim to /output/entry.txt."""

import os


# Judged entry: one line, 83 characters, 13 words.
ENTRY = "Consulted the ancient scrolls (scrolling up): nobody said what you think they said."

MAX_CHARS = 280
MAX_WORDS = 25


def validate(text: str) -> None:
    """Reject empty, multi-line, or over-limit entries."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry exceeds {MAX_WORDS} words")


def main() -> None:
    """Validate the entry, then persist it exactly with no trailing newline."""
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
