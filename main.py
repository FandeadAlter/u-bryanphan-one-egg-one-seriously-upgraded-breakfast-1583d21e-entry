#!/usr/bin/env python3
"""One Egg, Built-In Toast.

Writes the single entry line for make.fun's
"One Egg, One Seriously Upgraded Breakfast" bounty.
Pure standard library, deterministic: the same line every run.
"""

import os

LINE = (
    "Toast 1 tbsp panko in butter, crack one egg over the crumbs, "
    "then cover on low until the white sets: a crisp toast crust "
    "without a slice of bread."
)


def main() -> None:
    assert 1 <= len(LINE) < 180, len(LINE)
    assert "http" not in LINE and "#" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
