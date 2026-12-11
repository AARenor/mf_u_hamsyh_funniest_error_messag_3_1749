"""Write this make.fun entry's single text to the chosen output directory."""

import os
import sys
from pathlib import Path

TEXT = (
    "ERR_GROUP_201: You asked who had the folding table; "
    "now the chat has 63 folding tables and no one can find a chair."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
