"""Works on my machine entry.

The confession: the machine works because of one uncommitted
config file nobody dares to open, least of all production.
"""

import os

LINE = (
    "It works on my machine because we have an understanding: I "
    "never ask what that one uncommitted config file does, and "
    "it never tells production a thing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
