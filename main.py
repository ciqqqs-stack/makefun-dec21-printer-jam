#!/usr/bin/env python3
"""Printer-jam one-liner entry: writes entry.txt for the grader."""
import os
from pathlib import Path

# The printer claims the jam was protective: it read the review,
# panicked on the owner's behalf, and ate the evidence.
ENTRY = (
    "I didn't jam — I read your performance review, panicked for "
    "you, and ate the evidence. You're welcome."
)


def output_path() -> Path:
    """Resolve where the grader expects entry.txt."""
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)  # echo for local verification


if __name__ == "__main__":
    main()
