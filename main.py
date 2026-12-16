"""Mirror note v5: sentence added -- life, with parole for coffee.

v4 convicted. v5 sentences: a lifetime of mornings, which turns
the joke into a vow, and the coffee parole keeps it a note a
real partner would actually leave on a mirror.
Gate: entry.txt, 1-140 characters, one line.
"""

import os

# Revision: parole last, the smallest mercy after the vow.
NOTE = (
    "Morning, gorgeous. Evidence: my hoodie, drowned socks, "
    "hostage toothbrush. Sentence: a lifetime of mornings. "
    "Parole: coffee."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    assert "\n" not in NOTE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
