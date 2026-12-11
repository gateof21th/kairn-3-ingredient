#!/usr/bin/env python3
"""Write the one-line 3-ingredient recipe entry to /output/entry.txt.

Competition: "The 3-Ingredient Home Recipe That Tastes Expensive".
Rules honoured here:
  * exactly one line, at most 160 characters;
  * exactly three ingredients, each named in the line;
  * one small technique (the trick) that makes cheap ingredients
    taste like a restaurant plate.

The trick: tempering egg yolks with hot, starchy pasta water and
tossing off the heat emulsifies them into a glossy sauce instead
of scrambling them.
"""

import os

# The entry itself: quantities first (so a home cook can follow it),
# then the tempering trick, then the payoff in the final clause.
LINE = (
    "Boil 200g spaghetti; whisk 2 egg yolks + 40g finely grated Parmesan, "
    "temper with hot pasta water, toss off heat 60s till glossy, silky "
    "sauce coats each strand."
)

# The three ingredients, spelled exactly as they appear in LINE.
INGREDIENTS = ("spaghetti", "egg yolks", "Parmesan")

OUTPUT_PATH = "/output/entry.txt"


def check_entry(line: str) -> None:
    """Self-checks: fail loudly rather than write an out-of-spec entry."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, f"entry length {len(line)} outside 1-160"
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not have outer whitespace"
    assert line.endswith("."), "entry should read as a finished sentence"

    # Exactly three ingredients, each named in the line.
    assert len(INGREDIENTS) == 3, "competition asks for 3 ingredients"
    for ingredient in INGREDIENTS:
        assert ingredient in line, f"missing ingredient: {ingredient}"

    # Quantities make it cookable, not just evocative.
    for quantity in ("200g", "2 egg yolks", "40g"):
        assert quantity in line, f"missing quantity: {quantity}"

    # The trick must be explicit: temper with hot pasta water (the heat
    # and starch do the emulsifying), then toss off the heat so the
    # yolks gloss instead of scrambling.
    for cue in ("temper", "hot pasta water", "off heat", "glossy"):
        assert cue in line, f"missing technique cue: {cue}"


def main() -> None:
    """Validate the entry, then write it to OUTPUT_PATH."""
    check_entry(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
