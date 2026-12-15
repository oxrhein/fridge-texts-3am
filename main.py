"""The one line a fridge would text its owner at 3am.

The fridge is dry, slightly needy, and oddly observant: it has counted
exactly how many times it was opened since midnight, it noticed that
nothing was taken, and it is reporting on the emotional state of the
cheese. The twist is saved for the last words, because a fridge that
has been stared into four times has earned the final word.
"""

import os
from pathlib import Path

LINE = (
    "You've opened me four times since midnight and taken nothing — "
    "the cheese is starting to take it personally."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
