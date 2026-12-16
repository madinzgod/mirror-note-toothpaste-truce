"""Mirror note v4: a courtroom in the bathroom.

v3 chose them. v4 puts the evidence on trial -- hoodie stolen,
socks drowned, toothbrush hostage -- then acquits on the one
charge that matters, which is funnier and warmer at once.
Gate: entry.txt, 1-140 characters, one line.
"""

import os

# Revision: evidence escalates hoodie -> socks -> hostage.
NOTE = (
    "Morning, gorgeous. Evidence: my hoodie, drowned socks, "
    "toothbrush hostage. Verdict: guilty of being my favourite."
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
