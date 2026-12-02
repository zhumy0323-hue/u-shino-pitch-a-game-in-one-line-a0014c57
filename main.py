"""Pitch a Game in One Line — entry writer.

Writes the one-line game pitch to /output/entry.txt (or $MAKEFUN_OUTPUT).
Python 3.13, standard library only. Deterministic: same bytes every run.
"""

import os

ENTRY = (
    "PAPER TRAIL: a murder mystery where every clue is a letter "
    "you must fold, burn, or post \u2014 and the killer keeps writing back to you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, limit is 140"
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
