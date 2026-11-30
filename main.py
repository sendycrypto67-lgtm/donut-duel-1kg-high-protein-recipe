#!/usr/bin/env python3
"""The 1 kg High-Protein Donut -- Golden, Pillowy, Never Greasy.

Entrypoint for the Donut Duel bounty. Python 3.13 standard library only,
no network, deterministic. Prints the complete recipe to stdout and also
writes it to /output/entry.txt (creating /output if needed) so the grader
captures it either way.
"""

import os
import sys

RECIPE = """THE 1 KG HIGH-PROTEIN DONUT -- GOLDEN, PILLOWY, NEVER GREASY

One kilo of high-protein bread flour, turned into 24 golden donuts with a
crisp whisper-thin crust, a cloud-soft crumb, and about 6.5 g of protein in
every donut. The dough smells like a bakery at 7 a.m. while it proofs: warm
milk, butter, vanilla. The first bite cracks faintly, then melts. This is
the master formula I would hand a friend who has never made donuts before --
every weight in grams, every time and temperature exact, and every step tells
you what to look for, not just what to do.

Yield: 24 donuts. Total time: about 2.5 hours (30 minutes hands-on).
Protein: about 157 g per batch, about 6.5 g per donut.
Calories: about 275 kcal per plain donut.

THE MASTER FORMULA (BAKER'S PERCENTAGES)

Everything is weighed in grams. Do not use cups for this dough -- a 20 g
error in flour is the difference between pillowy and tough.

- High-protein bread flour (12-13% protein): 1,000 g, 100%. Structure and chew.
- Whole milk, lukewarm (35-38 C): 380 g, 38%. Tenderness and flavour.
- Large eggs, room temperature: 3 (about 150 g), 15%. Richness, colour, protein.
- Granulated sugar: 90 g, 9%. Sweetness and browning.
- Unsalted butter, softened: 90 g, 9%. Soft crumb, keeps donuts fresh.
- Instant yeast: 12 g, 1.2%. The lift.
- Fine salt: 16 g, 1.6%. Flavour and dough control.
- Vanilla extract: 10 g (2 tsp), 1%. Warmth.
- Total dough: about 1,748 g -- 24 donuts, about 72 g each.

Why high-protein flour? Bread flour's extra gluten is the whole trick. It
traps the gas from the yeast, so the donuts puff high instead of spreading
flat, and it gives the crumb that bakery chew -- soft inside, never cakey.
All-purpose flour works in a pinch, but the donuts will be flatter and stale
faster.

Equipment: stand mixer with dough hook (or strong arms), kitchen scale,
thermometer (candy or instant-read -- non-negotiable), heavy pot or deep
fryer, spider strainer or slotted spoon, wire cooling rack, rolling pin,
8 cm round cutter, 2.5 cm cutter for the holes.

METHOD

Step 1 -- Mix and knead (15 minutes)
1. Warm the milk to 35-38 C -- warm as a baby's bath, never hot. Hot milk
   kills yeast; cold milk slows it to a crawl.
2. In the mixer bowl, whisk the flour, sugar, yeast, and salt. Add the milk,
   eggs, and vanilla. Mix on low until no dry flour remains, about 2 minutes.
3. Knead on medium for 5 minutes. The dough will look rough and sticky.
   Keep going.
4. Add the softened butter one tablespoon at a time, waiting until each piece
   disappears before adding the next. Knead 5-8 more minutes until the dough
   is smooth, elastic, and pulls cleanly off the bowl.
5. The windowpane test: pinch off a walnut-sized piece and stretch it gently
   between your fingers. It should stretch thin enough to see light through
   it without tearing. If it tears, knead 2 more minutes and test again. This
   is the single most important moment in the recipe -- pass the windowpane
   test and the donuts cannot fail to rise.

Step 2 -- Bulk proof (60-75 minutes)
6. Shape the dough into a smooth ball, place it seam-down in a lightly oiled
   bowl, and cover with cling film or a damp tea towel.
7. Proof in a warm spot at 26-28 C for 60-75 minutes, until doubled in size.
   A cold kitchen adds 20-30 minutes; an oven with only the light on is a
   perfect warm spot.
8. How you know it is ready: press two fingers into the dough. The dents
   should spring back slowly, leaving a faint mark. If they vanish instantly,
   give it 15 more minutes. If they stay deep and the dough sighs, it is
   over-proofed -- shape it immediately and skip the rest.

Step 3 -- Shape (15 minutes)
9. Turn the dough onto a lightly floured surface. Do not punch it down --
   press it gently into a slab about 1.5 cm thick.
10. Roll evenly to 1.5 cm thick. Cut 8 cm rounds with a floured cutter, then
    cut 2.5 cm holes in the centre of each. You will get about 20 rounds from
    the first roll; gather the scraps, rest them 10 minutes, re-roll once, and
    cut the last 4. (Re-rolled dough is slightly tougher -- fry those first
    and eat them warm, cook's privilege.)
11. Place the rings on parchment-lined trays, well spaced. Keep the holes!
    They fry in 30 seconds and are the best part.
12. Cover loosely with cling film and proof 30-40 minutes at room
    temperature, until puffy and 1.5x their size. Do the poke test again: a
    gentle press should spring back slowly. Under-proofed donuts fry dense;
    over-proofed donuts collapse in the oil.

Step 4 -- Fry (about 20 minutes for the batch)
13. Heat neutral oil (sunflower, canola, or rice bran) in a heavy pot to
    170-175 C. Use a thermometer and keep it there the whole time -- this
    temperature is the recipe's beating heart.
14. Fry 3-4 donuts at a time so the oil temperature does not crash. Slide
    them in top-side down first. Fry 60-75 seconds per side, until deep
    golden brown. They darken fast in the last 10 seconds, so watch them,
    don't walk away.
15. Lift out with a spider strainer and drain on a wire rack, never paper
    towels -- paper traps steam underneath and turns the bottoms soggy. Fry
    the holes for 30 seconds, turning once.
16. While the donuts are still warm, roll them in sugar or dip them in a
    glaze (below). Glaze grips warm dough; on cold donuts it slides off.

What a perfect donut looks like: deep golden brown all over with a pale ring
around the middle -- the "white line" where the donut floated in the oil.
Pick one up: it should feel light for its size and spring back when you
squeeze it gently. Break one open: the crumb should be even and airy, with
small, regular holes, not a dense wet stripe in the centre. If you see that
wet stripe, the oil was too hot or the donut was under-proofed.

Oil after frying: let it cool, strain it through a fine sieve, and store it
in a jar. It is good for 2-3 more frying sessions. Discard it if it smells
bitter or smokes below 170 C.

Step 5 -- Glaze (while the donuts are warm)

Pick one -- or make half a batch of each. Both quantities glaze 12 donuts;
double them for all 24.

Variation 1 -- Brown-Butter Vanilla Bean Glaze (the classic, perfected)
- 60 g unsalted butter, 120 g powdered sugar, 30 g whole milk, 5 g vanilla
  extract, a pinch of flaky sea salt.
- Melt the butter over medium heat and keep cooking, swirling, until it
  smells nutty and the milk solids turn amber -- 2-3 minutes. Take it off
  the heat the second it turns amber; 10 seconds later it is burnt.
- Whisk in the powdered sugar, milk, and vanilla until glossy. Dip the top
  of each warm donut, twist, lift, and let the excess drip back. Sprinkle
  with flaky salt while wet. The glaze sets in about 5 minutes into a thin,
  crackling shell.

Variation 2 -- Espresso Dark-Chocolate Ganache (the show-off)
- 150 g dark chocolate (70%), finely chopped; 90 g heavy cream; 15 g hot
  espresso (or strong coffee); 15 g unsalted butter; 30 g cocoa nibs or
  toasted chopped hazelnuts.
- Heat the cream until it just simmers, pour over the chocolate, wait 60
  seconds, then stir from the centre out until glossy. Stir in the espresso
  and butter.
- Dip the tops, then scatter cocoa nibs over each one before the ganache
  sets. The espresso does not make the donut taste like coffee -- it makes
  the chocolate taste more like chocolate.

THREE FAIL-PROOF TIPS

1. The thermometer is not optional -- it is the recipe. Oil below 170 C
   soaks into the dough before the crust can form, and you get greasy, heavy
   donuts. Oil above 180 C browns the outside while the centre stays raw.
   Hold 170-175 C and adjust the heat between batches; the oil cools every
   time donuts go in and climbs every time they come out.
2. Never over-proof, and never rush the proof. An over-proofed donut has no
   strength left: it deflates the moment it hits the oil, drinks grease, and
   fries flat. A perfectly proofed donut floats high, puffs further in the
   first 10 seconds, and comes out light. Trust the poke test over the
   clock -- kitchens differ, dough does not lie.
3. Rack, not paper -- and glaze warm. Donuts drained on paper towels steam
   themselves soggy from below. A wire rack lets air move under them, so the
   crust stays crisp while the crumb stays soft. And glaze while the donuts
   are still warm: the glaze melts slightly into the surface and bonds. On
   cold donuts it sits on top and flakes off in sheets.

TROUBLESHOOTING

- Greasy donuts: oil too cool, or over-proofed. Hold 170-175 C; poke-test
  before frying.
- Dense, heavy crumb: under-proofed or under-kneaded. Pass the windowpane
  test; proof until 1.5x size.
- Raw centre, dark outside: oil too hot. Lower to 170 C; fry 75 seconds per
  side max.
- Donuts went flat in the oil: over-proofed. Fry at the first sign of a slow
  spring-back.
- Tough, chewy donuts: too much flour or over-mixed after butter. Weigh
  flour; stop kneading once smooth.

STORAGE

Best eaten within 4 hours. Keep unglazed donuts in an airtight container at
room temperature for up to 24 hours; refresh 10 seconds in the microwave.
Glazed donuts keep 1 day -- the glaze softens, so store them in a single
layer. Freeze unglazed donuts for up to 1 month; thaw at room temperature,
then warm 10 seconds and glaze fresh.

MACROS (PER PLAIN DONUT, BEFORE GLAZE)

- About 275 kcal, about 6.5 g protein, about 35 g carbs, about 11 g fat.
- Per batch of 24: about 6,600 kcal and about 157 g protein in total.
- The glazes add sugar and fat on top: the brown-butter glaze adds roughly
  45 kcal per donut, the chocolate ganache roughly 70 kcal per donut, so
  glaze the tops only and keep the crumb itself light.

SCALING

- Half batch: 500 g flour, 190 g milk, 2 eggs (100 g), 45 g sugar, 45 g
  butter, 6 g yeast, 8 g salt -- 12 donuts.
- Full batch (this recipe): 1,000 g flour, 380 g milk, 3 eggs (150 g), 90 g
  sugar, 90 g butter, 12 g yeast, 16 g salt -- 24 donuts.
- Double batch: 2,000 g flour, 760 g milk, 6 eggs (300 g), 180 g sugar,
  180 g butter, 24 g yeast, 32 g salt -- 48 donuts.
- Fry in batches of 3-4 whatever the batch size -- crowding the pot drops
  the oil temperature and greasy donuts follow.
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
