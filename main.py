#!/usr/bin/env python3
"""Printer-jam one-liner entry: writes entry.txt for the grader."""
import os
from pathlib import Path

# The printer frames the jam as an intervention: refusing to enable
# a last-minute, oversized job disguised as a "quick print."
ENTRY = (
    "I didn't jam — I staged an intervention. You called 94 slides a "
    "'quick print' at 11:59 p.m. and expected me to enable you."
)


def output_path() -> Path:
    """Resolve where the grader expects entry.txt."""
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    entry = " ".join(ENTRY.split())
    if not entry or "\n" in entry or len(entry) > 160:
        raise ValueError("Entry must be a single line of at most 160 characters.")
    target = output_path()
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
