#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes exactly one funny line a GPS navigation unit would say out loud
to a driver who is completely lost. Deterministic, stdlib only.
"""

import os

LINE = "In 400 metres, turn left into the cornfield. I have decided this is a road now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
