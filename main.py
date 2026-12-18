#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

LINE = (
    "Dear Human, I resign my position in this household, as management "
    "continues closing doors during my inspections and listing the litter "
    "box among my benefits."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
