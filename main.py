#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards - round-3 entry.

Brief: one late-night dish from cupboard odds and ends, 600-950 characters
(strict cap 1000), several lines, ingredients with exact ratios, a
step-by-step method and one pro tip. Judged head to head on usefulness,
clarity and flavour. Entry fee verified null (free) before building.

Three original candidates drafted in this session:

A. CHOSEN - brown-butter oat risotto with frozen peas and a crispy egg.
   Rolled oats are the one pantry staple nobody expects to become risotto,
   yet they turn creamy in five minutes with no stirring vigil. Brown
   butter, peas, cheese and a lacy-edged egg make it craveable, and the
   closing line lands the discovery: porridge becomes risotto.

B. REJECTED - tinned tomato soup poured over butter-toasted stale-bread
   cubes with a cheese pull. Cozy, but it reads as a snack assembled from
   a tin rather than a cooked rescue, and tomato-soup entries crowd the
   field; the flavour payoff is predictable.

C. REJECTED - cocoa mug cake with a molten peanut-butter centre. Sweet
   would stand out, but a tired cook at 2 a.m. usually wants supper, not
   pudding, and microwave mug cakes are a well-worn format the judge has
   seen many times; usefulness loses to candidate A.

No sardines, no mustard, no crumb topping, no skillet framing: that angle
collapsed in round 2, so this is a fresh dish, not a rewrite.
"""

import os

CARD = """\
1:58 A.M. Brown-Butter Oat Risotto, Crispy Egg - 12 min, 1 pan, serves 1
You need: 60g rolled oats, 350ml hot water + 1/2 stock cube, 80g frozen
peas, 15g butter, 1 garlic clove sliced (or 1/4 tsp powder), 20g grated
hard cheese, 1 egg, 1 tsp lemon juice or vinegar, chilli flakes, salt,
black pepper.
1) Melt butter in a small pan on medium, 2 min, until amber and nutty;
add garlic for 30 seconds.
2) Stir in oats, toast 1 min. Add stock a third at a time, stirring and
letting each third soak in - about 5 min - until creamy and spoonable,
never soupy.
3) Fold in peas, cook 2 min. Off heat stir in cheese, lemon, pepper and
a pinch of salt. Rest 1 min; it thickens like risotto.
4) Same pan, a drizzle of oil: fry the egg 2 min for lacy-crisp edges
and a runny yolk. Slide it on top, chilli flakes over.
Pro tip: leave the oats a touch loose - they set fast. Break the yolk,
stir once, and porridge becomes risotto."""


def main():
    assert 600 <= len(CARD) <= 950, len(CARD)
    print(CARD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(CARD + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
