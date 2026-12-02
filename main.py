#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 TV remote control.

Writes one sentence (1-280 chars) to /output/entry.txt.
"""

TEXT = (
    "Remote Control, 2026 \u2014 a handheld wand of twenty-seven buttons that summoned "
    "moving pictures from the glowing wall slab, most buttons never understood, and "
    "the wand itself most often lost between the couch cushions, where archaeologists "
    "still find them in ritual burial."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
