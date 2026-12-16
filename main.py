"""Mirror note v3: the crimes get evidence, the verdict gets a vow.

v2 listed mess. v3 adds proof of a shared life (my hoodie, your
playlist, two mugs) so the compliment is earned by history, not
just this morning, and ends on choosing them again daily.
Gate: entry.txt, 1-140 characters, one line.
"""

import os

# Revision: bathroom chosen before you, so the vow escalates.
NOTE = (
    "Morning, gorgeous: my hoodie, your playlist, socks in the "
    "sink, hair in revolt - I'd still pick this bathroom, and you."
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
