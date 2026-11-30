#!/usr/bin/env python3
"""The 1 kg High-Protein Donut -- Golden, Pillowy, Never Greasy.

Entrypoint for the Donut Duel bounty. Python 3.13 standard library only,
no network, deterministic. Prints the complete recipe to stdout and also
writes it to /output/entry.txt (creating /output if needed) so the grader
captures it either way.
"""

import os
import sys

RECIPE = """1 KG HIGH-PROTEIN DONUTS (24)
Flour 1000g, milk 380g (35-38C), eggs 3, sugar 90g, butter 90g, yeast 12g, salt 16g.
KNEAD: Mix dry; add milk and eggs. Knead 5 min, add butter bit by bit, knead 5-8 min more till smooth. Windowpane: stretch thin, no tears.
PROOF: Cover, proof 60-75 min at 26-28C till doubled. Poke: dents spring back slowly.

SHAPE: Roll 1.5cm, cut 8cm rounds, 2.5cm holes. Proof 30-40 min to 1.5x.
FRY: Oil 170-175C, 3-4 at a time, 60-75 sec a side till golden. Drain on a rack.

GLAZE 1 - Brown butter: brown 60g butter; whisk in 120g icing sugar, 30g milk, 5g vanilla; dip warm, add flaky salt.
GLAZE 2 - Espresso chocolate: pour 90g hot cream on 150g dark chocolate, rest 60 sec, stir glossy; add 15g espresso, 15g butter; dip, scatter cocoa nibs.

TIPS: 1) Hold 170-175C: cooler = greasy, hotter = raw centre. 2) Never over-proof: donuts collapse and soak grease. 3) Rack-drain, glaze warm: soft and crisp, never soggy.

"""


def main() -> int:
    text = RECIPE.strip() + "\n"
    sys.stdout.write(text)
    sys.stdout.flush()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Stdout already carries the recipe; a missing /output is not fatal.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
