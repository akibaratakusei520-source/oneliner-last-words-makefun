"""Last Words at 1 Percent — a one-line entry for make.fun.

The joke: a phone battery at one percent delivers its final words,
a confession that the only real regret is every update postponed
until the very last moment.
"""

import os
from pathlib import Path

LINE = (
    "Battery at 1%. My final words: I regret nothing "
    "\u2014 except all those updates I postponed until now."
)


def output_dir() -> Path:
    """Where the entry file goes; the harness sets MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(target: Path) -> Path:
    """Write the line to entry.txt, creating the folder if needed."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def check_line_is_single_line() -> None:
    """Guard: the entry must stay exactly one line, no stray newlines."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")


def main() -> None:
    check_line_is_single_line()
    destination = write_entry(output_dir() / "entry.txt")
    print(f"Wrote one line to {destination}")


if __name__ == "__main__":
    main()
