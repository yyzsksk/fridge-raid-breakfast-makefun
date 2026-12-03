"""Fridge Raid Breakfast: Crispy Oat & Egg Pan-Cake with Cool Chilli Yogurt.

Writes the complete 10-minute, high-protein student breakfast recipe to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: the
same bytes on every run.

Cook-through notes (v2 revision): the seasonings now carry an amount
("a pinch each"), the yogurt split is explicit (40g in, 40g on top), the
mix is spooned in rather than tipped, the cake is left alone while the
base crisps, and the flip uses the plate method so a thick oat cake does
not break — all steps a tired student can follow in 10 minutes, one pan.
"""

import os

RECIPE = """Crispy Oat & Egg Pan-Cake with Cool Chilli Yogurt
Serves 1 · 10 minutes · 1 pan · ~38g protein

Ingredients:
- 2 eggs
- 40g rolled oats
- 80g Greek yogurt
- 30g grated cheddar
- 80g frozen peas and sweetcorn
- 1 slice bread
- 1 tsp oil, a pinch each of salt, pepper, chilli flakes

Steps:
1. Beat the eggs in a bowl, then stir in the oats, half the yogurt (40g), the cheddar, peas and sweetcorn, salt and pepper. Rest 1 minute so the oats soak.
2. Heat the oil in a pan on medium-high. Spoon in the mix, press flat into one thick cake, and fry 4 minutes, leaving it alone, until the base is crisp and golden.
3. Flip it with a plate — slide the cake out, turn the pan over it, slide it back in — then fry 3 minutes more until set and browned at the edges. Toast the bread while it finishes.
4. Slide the cake onto the toast, spoon over the rest of the yogurt, and finish with chilli flakes. Eat hot.

Crisp outside, soft cheesy middle, cool yogurt on top — full till lunch.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
