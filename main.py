#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas) to /output/entry.txt.
Standard library only; no network, no secrets, no environment reads.
"""

import os

RECIPE = """1 lb (454 g) each: flour, soft butter, caster sugar, eggs (about 8), very ripe black-skinned bananas.

Oven 350F (175C). Grease and line a 9x5-in loaf pan.

Cream butter and sugar 4 min until pale. Beat in eggs one at a time. Mash bananas, stir in. Fold in flour in two goes, just until no streaks.

Pour in, level, bake 55-65 min until deep golden; skewer comes out clean, top springs back. Cool 10 min in pan, then on a rack.

Eat warm: tender moist crumb, caramel edge, banana in every bite, kitchen smelling of warm banana.

VARIATIONS: 1) Chocolate walnut: fold in 100 g dark chocolate chunks and 80 g toasted walnuts. 2) Cream-cheese frosting: 150 g cream cheese, 60 g butter, 100 g icing sugar on the cooled cake.

TIPS: 1) Moist crumb: black-skinned bananas; never overmix once flour is in. 2) Even rise: room-temperature butter and eggs; don't open the oven for 30 min. 3) Banana flavour: the riper the bananas, the stronger the flavour; under-ripe bakes bland and dry.
"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)
    text = RECIPE
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
