#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe.

Writes a single-line, at most 160-character McDonald's-style cheeseburger
recipe to /output/entry.txt.
"""

import os

RECIPE = (
    "Sear a thin beef patty 2 min a side, melt American cheese on top, "
    "stack on a sesame bun with pickles, diced onion, ketchup, mustard "
    "\u2014 joy between two buns."
)


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
