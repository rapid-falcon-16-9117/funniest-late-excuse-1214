"""Write a one-line excuse for being late to the output directory."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 my 8:10 train was actually on time, "
    "and after three years of delays I wasn't emotionally prepared."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
