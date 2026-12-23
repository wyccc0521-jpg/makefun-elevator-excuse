#!/usr/bin/env python3
"""Write a one-line elevator excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I am not stuck; I am boycotting Floor 3 until it stops pressing "
    "both arrows and expecting me to guess which way its life is going."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
