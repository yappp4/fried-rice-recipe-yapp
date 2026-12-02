#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried-rice recipe to <output>/entry.txt.
Deterministic: no randomness, no clock, no network, no input files.
The output directory comes from MAKEFUN_OUTPUT_DIR (the grader sets it
to /output); it is never hardcoded and never chmodded itself -- only the
file we write inside it is set to mode 0644.
"""

import os
import stat

RECIPE = """THE SERIOUSLY UPGRADED FRIED RICE
Golden Garlic-Butter Chicken Fried Rice with Crispy Shallots & Wok Hei
=====================================================================

Why this is an upgrade: plain white rice becomes a smoky, savoury,
golden-grained main dish. Cold day-old jasmine rice, a screaming-hot
wok, a glossy seven-part sauce, butter-browned garlic, seared chicken
and a shower of crispy shallots -- every grain separate, every bite
seasoned.

Serves: 2 generously as a main (3 as a side)
Active time: about 20 minutes (plus 10 minutes marinating)
Equipment: a wok or a large heavy skillet, a spatula, a small bowl

INGREDIENTS -- exact measures
------------------------------
RICE
  - 3 cups (about 600 g) cooked jasmine rice, made yesterday,
    chilled overnight in the fridge, grains broken apart by hand

THE SAUCE (mixed in a small bowl before you start)
  - 2 tablespoons light soy sauce
  - 1 tablespoon dark soy sauce (for colour, not salt)
  - 1 tablespoon oyster sauce
  - 1 teaspoon fish sauce
  - 1 teaspoon toasted sesame oil
  - 1/2 teaspoon sugar
  - 1/4 teaspoon ground white pepper

PROTEIN
  - 250 g boneless, skinless chicken thigh, cut into 1 cm dice
  - Marinade: 1 tablespoon light soy sauce, 1 teaspoon Shaoxing
    wine, 1 teaspoon cornstarch, 1/2 teaspoon sesame oil

VEGETABLES
  - 100 g frozen peas and diced carrots (no need to thaw)
  - 3 spring onions, whites and greens sliced separately
  - 1 small red chilli, deseeded and finely sliced (optional)

EGG
  - 2 large eggs, beaten with a pinch of salt

AROMATICS & FAT
  - 5 garlic cloves, finely chopped
  - 1 tablespoon fresh ginger, finely grated
  - 4 shallots, thinly sliced into rings
  - 2 tablespoons neutral oil (peanut or sunflower)
  - 1 tablespoon unsalted butter

METHOD -- step by step, with time and heat
-------------------------------------------
Step 1 -- Marinate the chicken (10 minutes, no heat).
  Toss the diced chicken with the marinade ingredients until every
  piece is glossy. Set aside while you prep everything else. Mix
  the sauce bowl now, so nothing waits on you later.

Step 2 -- Fry the shallots (3-4 minutes, medium heat).
  Heat 2 tablespoons oil in the wok over medium heat. Fry the
  shallot rings, stirring, until deep golden and crisp, 3-4 minutes.
  Lift out with a slotted spoon onto paper towel and salt lightly.
  Leave the fragrant oil in the wok.

Step 3 -- Sear the chicken (3-4 minutes, highest heat).
  Turn the heat to maximum and wait until the oil just smokes.
  Spread the chicken in one layer; do not move it for 90 seconds
  so it browns. Stir-fry 2 more minutes until cooked through and
  charred at the edges. Remove to a plate.

Step 4 -- Scramble the eggs (60-90 seconds, medium-high heat).
  Add the butter to the wok. Pour in the beaten eggs and let them
  set for 20 seconds, then push into soft, large ribbons with the
  spatula, 60-90 seconds total. Remove while still slightly glossy;
  they finish cooking later.

Step 5 -- Bloom the aromatics (30 seconds, high heat).
  Add the garlic, ginger and spring-onion whites. Stir-fry 30
  seconds until the garlic smells nutty -- never brown, it turns
  bitter. Add the peas, carrots and chilli; toss 1 minute.

Step 6 -- Fry the rice (3-4 minutes, highest heat).
  Add the cold rice, breaking any clumps with the spatula. Spread
  it flat, press it down, and leave it alone for 60 seconds so the
  bottom chars and smokes -- that is the wok hei. Toss, press, and
  rest again. Total 3-4 minutes, until the grains jump and dance
  when you toss them and the pan smells toasty, like popcorn.

Step 7 -- Sauce it (1-2 minutes, high heat).
  Pour the sauce around the hot edges of the wok, not onto the
  rice, so it sizzles and caramelises before you toss. Fold the
  rice through it for 1-2 minutes until every grain is glossy and
  evenly amber. Return the chicken and eggs; toss 30 seconds.

Step 8 -- Finish and serve (1 minute, heat off).
  Kill the heat. Fold in the spring-onion greens. Taste: it should
  be salty-savoury with a sweet edge and a smoky finish; add a few
  drops of soy only if it needs it. Serve at once, topped with the
  crispy shallots and extra chilli.

TWO VARIATIONS
--------------
1. Spicy Gochujang Pork Belly.
   Swap the chicken for 250 g pork belly, sliced 5 mm thick, and
   swap the sauce: keep the soy sauces, replace the oyster sauce
   with 1 tablespoon gochujang and add 1 teaspoon honey. Sear the
   pork 4-5 minutes on high heat until the edges crisp, then follow
   the same steps. Finish with toasted sesame seeds.

2. Mushroom-Miso Vegetarian.
   Drop the chicken and fish sauce. Use 250 g mixed mushrooms
   (shiitake + oyster), torn into strips, seared 4 minutes on high
   heat until browned, and whisk 1 tablespoon white miso into the
   sauce bowl. Add 100 g edamame with the peas. The miso gives the
   deep savoury hit the meat used to carry.

THREE TIPS -- separate grains, smoky, never soggy
--------------------------------------------------
1. Cold, day-old rice only. Fresh hot rice is wet and steams into
   mush. Rice chilled overnight firms up and its surface dries, so
   the grains stay separate in the wok. If you must cook fresh,
   spread it on a tray and chill it uncovered for at least 1 hour.
2. The wok must be screaming hot, and never crowded. Heat it until
   a drop of water evaporates on contact, cook the chicken in one
   layer, and fry the rice in one batch. A crowded pan drops the
   temperature and the rice steams instead of frying -- that is
   where sogginess and the missing smokiness come from.
3. Sauce around the edges, then leave the rice alone. Pouring sauce
   straight onto the rice soaks it; pouring it onto the hot wok
   caramelises it in seconds. Then press the rice flat and let it
   sit a full minute before tossing: the charred, smoky bottom is
   the whole point of fried rice.

Enjoy -- one bowl, seriously upgraded.

Serve with: cool cucumber ribbons and a spoonful of chilli crisp
on the side; the cold crunch against the smoky rice is the contrast
that makes the dish. Scales cleanly: double everything except the
sauce (use 1.5x) and fry in two batches so the wok stays hot.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "out")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(target, 0o644)
    print("wrote %s (%d bytes)" % (target, len(RECIPE.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
