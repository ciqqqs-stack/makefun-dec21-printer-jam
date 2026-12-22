#!/usr/bin/env python3
"""Write the printer excuse to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "I didn't jam — I read your performance review, panicked on your "
    "behalf, and ate the evidence. You're welcome."
)

def main() -> None:
    # The grader reads entry.txt from MAKEFUN_OUTPUT_DIR when it is set.
    output_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
