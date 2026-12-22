#!/usr/bin/env python3
"""One Egg, Built-In Toast.

Writes the single entry line for make.fun's
"One Egg, One Seriously Upgraded Breakfast" bounty.
Pure standard library, deterministic: the same line every run.
The line is assembled from named technique steps, validated,
then written to entry.txt (in /output when that directory exists).
"""

import os

# The technique, in cooking order: the panko becomes the toast,
# so the egg needs no bread underneath it.
CRUMB_BASE = "Toast 1 tbsp panko in butter"
EGG_ON_CRUMBS = "crack one egg over the crumbs"
COVER_AND_SET = "then cover on low until the white sets"
PAYOFF = "a crisp toast crust without a slice of bread"


def build_line() -> str:
    """Assemble the entry: three steps, then the payoff after a colon."""
    steps = ", ".join((CRUMB_BASE, EGG_ON_CRUMBS, COVER_AND_SET))
    return f"{steps}: {PAYOFF}."


LINE = build_line()


def validate(line: str) -> None:
    """Guard the bounty constraints before anything is written."""
    assert 1 <= len(line) < 180, len(line)
    assert len(line) == 146, len(line)
    assert len(line.split()) == 29, len(line.split())
    assert "\n" not in line and line == line.strip()
    assert line.endswith(".") and line.count(":") == 1
    assert "http" not in line and "#" not in line
    # Every named technique step survives assembly, in order.
    positions = [line.index(part) for part in
                 (CRUMB_BASE, EGG_ON_CRUMBS, COVER_AND_SET, PAYOFF)]
    assert positions == sorted(positions), positions
    assert "one egg" in line and "1 tbsp panko" in line


def write_entry(line: str) -> str:
    """Write the line plus one trailing newline; return the path used."""
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return path


def main() -> None:
    validate(LINE)
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
