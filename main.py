#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (at most 200 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR, or /output when that variable is not set.
"""

import os
from pathlib import Path

LINE = (
    "Yesterday was payday and I held $1,612; today $1,450 rent, "
    "an $86 'small' sushi treat, $60.10 electric and forgotten "
    "$15.49 Netflix left me guarding 41 cents."
)


def check(line: str) -> str:
    """Guard the entry: one unpadded line of 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> None:
    line = check(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
