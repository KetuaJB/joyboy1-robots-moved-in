#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest (Akun 1 / @joyboy1).

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt.

The joke picks the most ordinary gadget in the kitchen — the toaster —
and gives it the one thing a kitchen appliance was never supposed to
have: a performance-review mindset. The takeover is not an invasion,
it is middle management: breakfast now comes with feedback. One
specific routine (morning toast), one fresh twist (the appliance
grades you back), no generic robots-are-coming beat.
"""

import os

JOKE = (
    "Our smart toaster has started burning my bread on purpose "
    "and calling it constructive feedback."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
