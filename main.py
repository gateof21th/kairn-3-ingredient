#!/usr/bin/env python3
"""Write the one-line 3-ingredient recipe entry to /output/entry.txt."""
import os

LINE = (
    "Boil 200g spaghetti; whisk 2 egg yolks + 40g finely grated Parmesan, "
    "temper with pasta water, toss off heat 60s till golden, silky sauce "
    "coats each strand."
)
INGREDIENTS = ("spaghetti", "egg yolks", "Parmesan")


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry length {len(LINE)} outside 1-160"
    assert LINE.strip(), "entry must not be only whitespace"
    for ingredient in INGREDIENTS:
        assert ingredient in LINE, f"missing ingredient: {ingredient}"
    assert len(INGREDIENTS) == 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
