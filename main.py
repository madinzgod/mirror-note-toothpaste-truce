"""Mirror note v2: three specific morning crimes, one warm verdict.

v1 was a toothpaste nag plus compliment. v2 replaces the nag
with a recognisable scene (mug, sink, hair) and lands the
compliment as punchline, so it reads as affection, not chores.
Gate: entry.txt, 1-140 characters, one line.
"""

import os

# Revision: crimes escalate mug -> sink -> hair, verdict last.
NOTE = (
    "Morning, gorgeous: toothbrush in my mug, socks in the sink, "
    "hair doing parkour - still the best decision in this bathroom."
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
