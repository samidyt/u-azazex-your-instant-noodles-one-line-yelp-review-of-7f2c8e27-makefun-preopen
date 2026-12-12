#!/usr/bin/env python3
"""make.fun entry: Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one Yelp-style review, spoken by a single pack of instant noodles
rating the person who keeps boiling it at 2am, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Self-contained: stdlib only, no sibling imports, no network, no secrets.
Deterministic: the same line every run.
"""

import os

ENTRY = (
    "\u2605 One star. 2:14am, third packet this week, and he boiled me in the "
    "unwashed mug \u2014 then asked why the assignment due at nine isn't "
    "done. I dissolved in three minutes and even I finished something."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
