#!/usr/bin/env python3
"""Print the worst pizza topping pitch and write it to the output file."""

import os

LINE = (
    "New pizza topping: one wet sock, baked until the edges go crispy and "
    "the middle stays soggy \u2014 the chef calls it farm-to-table, "
    "the doctor calls it a tetanus shot."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
