"""Mirror note v7: the witness is promoted to judge.

v6 called the cat as a bribed witness. v7 seats the cat on
the bench, names the bribe, and denies the appeal outright,
ending on the coffee invitation that keeps it warm.
Gate: entry.txt, 1-140 characters, one line.
"""

import os

# Revision: name the bribe (tuna) and deny the appeal in court
# language; both fit because "my" and the parole clause left.
NOTE = (
    "Morning, gorgeous. Evidence: hoodie, hostage toothbrush. "
    "Judge: cat, bribed with tuna. Sentence: lifetime mornings. "
    "Appeal denied. Coffee?"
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
