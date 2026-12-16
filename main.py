"""Mirror note v6: the courtroom gains a witness.

v5 convicted and sentenced. v6 adds a second character -- the
cat, called as witness -- and closes the appeal, so the note
now has evidence, witness, sentence, and the coffee parole.
Gate: entry.txt, 1-140 characters, one line.
"""

import os

# Revision: a plain witness is flat; a bribed cat is a character,
# and dropping "the" buys the room for it inside 140.
NOTE = (
    "Morning, gorgeous. Evidence: my hoodie, hostage toothbrush. "
    "Witness: cat, bribed. Sentence: lifetime mornings. "
    "No appeal. Parole: coffee."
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
