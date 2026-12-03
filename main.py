"""Fridge Raid Breakfast entry: writes one recipe text to /output/entry.txt.

The recipe is a fixed string: no clock, no randomness, no network, no input
files, so two runs on the same data produce byte-identical output. The program
only writes the single file the gate reads and leaves it world-readable
(mode 0644) so the grader, running as another user, can read it.
"""

import os
import stat

RECIPE = """Golden Fridge-Raid Eggy Oat Fritters

2 eggs \u00b7 40 g rolled oats \u00b7 30 g grated cheddar \u00b7 60 g frozen peas \u00b7 2 tbsp Greek yogurt \u00b7 1 tsp oil \u00b7 pinch of paprika, salt & pepper

1. Beat the eggs in a mug, then stir in the oats, cheddar, peas, paprika, salt and pepper. Rest 2 minutes so the oats soften and bind.
2. Heat the oil in a pan over medium heat. Spoon the mix into two patties and press flat with the back of the spoon.
3. Fry 3 minutes until the edges turn golden and crisp, then flip and fry 2 minutes more until set right through.
4. Slide onto a plate, dollop with the yogurt, and eat hot while the cheese is still stretchy \u2014 crisp outside, soft and cheesy inside, the cool yogurt cutting the richness.

~30 g protein per serving \u00b7 serves 1 \u00b7 10 minutes \u00b7 one pan, no washing-up mountain.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    # Fresh file, never a copy of a repo file (repo files are read-only 0444
    # in the grader, and a copy would keep that mode).
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    # Grader reads /output as another user: leave the file world-readable.
    os.chmod(path, 0o644)
    # Sanity: gate is 1-1000 chars, UTF-8, not only whitespace.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip(), "recipe is blank"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print("wrote %s (%d chars)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
