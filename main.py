"""Writes the one-line bathroom mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, gorgeous: toothpaste cap back on the tube, not in the sink - "
    "and yes, you still look better than last night's decisions."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    main()
