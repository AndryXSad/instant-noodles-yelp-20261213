"""One-line Yelp review, spoken by a single pack of instant noodles.

Design: fold the star rating into the packet's own voice, anchor it in one
specific night (2:08 a.m., Sunday's salad wilting in the crisper, four
nights a week), and land a single turn -- the 'cheat meal' is not the cheat,
it is the relationship, and the salad was the affair. Chosen from a local
tournament of fourteen candidates for the freshest angle and cleanest payoff
inside the 199-character limit.
"""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ He boiled me at 2:08 a.m. while Sunday's salad wilted in the "
    "crisper. He calls me a 'cheat meal.' Sir, at four nights a week, I'm "
    "the relationship; the salad was the affair."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 199 characters, one line only.
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
