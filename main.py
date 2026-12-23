"""Entry for the make.fun elevator excuse bounty.

Writes exactly one line -- the elevator's excuse for stopping
between floors -- to entry.txt in the output directory.
"""

import os
from pathlib import Path

EXCUSE_LINE = (
    "Sorry, the kid on 6 has ridden me up and down eleven times since "
    "breakfast, so I parked between floors — the one stop with no "
    "button he can press."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
