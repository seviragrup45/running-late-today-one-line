#!/usr/bin/env python3
"""One-line entry: the funniest reason you are running late today."""

import os

LINE = (
    "I'm late because my neighbor's goat escaped into my hallway, "
    "blocked the door, and refused to move until I paid the toll: one banana."
)


def main() -> None:
    print(LINE)
    try:
        if os.path.isdir("/output"):
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
