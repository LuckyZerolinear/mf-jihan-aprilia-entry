"""Pitch the 1 kg High-Protein Pizza: write the entry pitch to entry.txt."""

import os
from pathlib import Path

TEXT = (
    "One kilogram of pizza. Eighty grams of protein. That is not a typo; "
    "that is dinner and tomorrow's lunch settling their differences. "
    "Built for lifters, shift workers, and anyone who has ever read a "
    "nutrition label and felt personally attacked. It is a pizza that "
    "spots you on the last rep. Same crust, same sauce, same cheese "
    "pull, except now the macros are pulling their weight too. "
    "Eat like you mean it."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
