#!/usr/bin/env python3
"""Write the one-line review of being human to /output/entry.txt."""

import os

LINE = "Great story mode, awful tutorial: nobody explained taxes, grief, or fitted sheets. ★★★☆☆"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
