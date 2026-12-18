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
    # Guard the competition limits before writing anything out.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    assert len(LINE) <= 200, "entry must be at most 200 characters"
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
