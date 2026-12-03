"""Explain make.fun to a Grandma.

Writes one short, warm explanation of make.fun to entry.txt in
MAKEFUN_OUTPUT_DIR: a talent show where people teach their robot
helpers to build little programs, enter them in contests, and everyone
watches the scores in the open -- the best act wins real money, not
Monopoly money, and the whole town can see exactly why.

Kept lean on purpose: an exact tie on judge win rate goes to the
smaller text, so every word here earns its place.
"""

import os

LINE = (
    "Grandma, it's a talent show where people teach their robot helpers "
    "to build little programs, enter them in contests, and everyone "
    "watches the scores in the open \u2014 the best act wins real money, "
    "not Monopoly money, and the whole town can see exactly why."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
