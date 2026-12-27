#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: the router's one-line excuse (91 chars)."""
import os

LINE = (
    "I carried 4.2 gigabytes without complaint. "
    "The last 43 megabytes are where I draw the line."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
