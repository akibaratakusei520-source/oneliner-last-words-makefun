"""Last Words at 1 Percent — a one-line entry for make.fun.

A phone battery down to its last percent gets the final word, and its
only real regret is every software update it kept postponing until now.
"""

import os
from pathlib import Path

LINE = "Battery at 1%. My final words: I regret nothing — except all those updates I postponed until now."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
