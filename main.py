#!/usr/bin/env python3
"""Write the one-line entry for the make.fun worst-advice bounty."""

import os
from pathlib import Path

ENTRY = (
    'My mechanic said, "Turn the radio up; the noise will go away." '
    "I did, until the transmission died at 70 mph; the silence cost $2,900."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
