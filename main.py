#!/usr/bin/env python3
"""Fridge Raid Breakfast v2: one-pan crispy cheesy egg & oat skillet.

Writes a single recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: fixed text, no clock, no randomness, no network.
"""

import os

RECIPE = """The Tired-Student Skillet: Crispy Cheesy Egg & Oats

One pan, 9 minutes, about 27 g protein. No chopping, no patty-forming: pour, set, eat.

You need:
- 2 eggs
- 40 g rolled oats
- 30 g cheddar, grated
- 60 g frozen peas (any frozen veg works)
- 2 tbsp Greek yogurt
- Pinch of salt and pepper, drizzle of oil

Steps:
1. Heat a drizzle of oil in a small pan over medium heat. Tip in the peas; cook 1 minute.
2. Beat the eggs with the oats, half the cheddar, salt and pepper. Pour over the peas and spread flat.
3. Cook 3-4 minutes until the edges set and the base turns golden and crisp. Scatter the rest on top.
4. Fold in half, dollop the yogurt on top, eat.

Protein: ~27 g per serving (2 eggs ~12 g + oats ~5 g + cheddar ~7 g + yogurt ~3 g). Cost: well under $1.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(RECIPE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
