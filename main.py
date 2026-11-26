"""Lost sock status update entry for make.fun.

Writes exactly one line (<=120 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: stdlib only, no randomness, no network, no clock.
"""

import os
from pathlib import Path

LINE = "Day 3 under the bed: my twin still thinks I'm coming home. I'm not. I've started a family with the dust bunnies."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
