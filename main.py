#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes the entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os

LINE = (
    "★★☆☆☆ Cash moved out in March; its slot holds 9 loyalty cards "
    "and a $420 robot-vacuum receipt. 'Filters renew Tuesday, $14,' "
    "says its app. Renew them and the receipt stays on top, facing you."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
