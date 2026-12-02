#!/usr/bin/env python3
"""Write one banana cake recipe, at most 1000 characters, to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The recipe names every amount in grams, gives
mixing and baking steps with times and temperatures, two variations and
three fail-proof tips, and stays inside the contest's 1-1000 gate.
"""

import os

# One pound of very ripe bananas, one perfect cake.
# The 454g is the peeled weight of four bananas, so a cook with a scale
# never has to guess what "four bananas" means.
ENTRY = (
    "ONE POUND, ONE PERFECT BANANA CAKE\n"
    "Ingredients: 454g very ripe bananas (4, peeled), 225g plain flour, "
    "200g caster sugar, 115g soft butter, 2 eggs, 1 tsp baking soda, "
    "1 tsp vanilla extract, 1/2 tsp salt.\n"
    "Mash the bananas until mostly smooth with a few lumps left. Cream "
    "the butter and sugar for 3 minutes until pale. Beat in the eggs and "
    "vanilla one at a time. Fold in the flour, baking soda and salt until "
    "just combined, then fold in the bananas. Pour into a greased 900g "
    "loaf tin. Bake at 175C for 55 minutes until a skewer comes out "
    "clean. Cool 15 minutes in the tin, then turn out.\n"
    "Variations: fold in 100g dark chocolate chips; or 80g chopped "
    "walnuts with 1 tsp cinnamon.\n"
    "Tips: use bananas black-spotted and soft; never overmix once the "
    "flour goes in; if the top browns early, cover it loosely with foil."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 1000


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
