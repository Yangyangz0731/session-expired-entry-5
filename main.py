#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt with no trailing newline."""

import os

LINE = 'Your session timed out at the exact moment you finished, because the website wanted the last word and the last forty minutes.'


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
