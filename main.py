#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes the one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt: what goes in it, how a whole kilo still lands a high
protein count, and why it is worth baking.

Output contract: /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt),
UTF-8 text of 1-600 characters, not only whitespace (RULES gate).
"""

from pathlib import Path
import os

# Protein math, kept conservative so the headline stays believable:
# 250 g grilled chicken breast ~78 g, 150 g low-fat mozzarella ~36 g,
# 300 g strong bread flour ~36 g, 150 g Greek yoghurt ~15 g -- about
# 165 g in total, so "about 150 g" understates it rather than oversells.
ENTRY = (
    "ONE KILO (1 KG), ABOUT 150 GRAMS OF PROTEIN: this is pizza that eats like "
    "a cheat meal and fuels like a gym meal. The base is 300 g strong "
    "bread flour kneaded with 150 g Greek yoghurt and a pinch of salt, "
    "soft inside and crisp at the edges. Spread 150 g tomato passata, "
    "then 150 g torn low-fat mozzarella, 250 g sliced grilled chicken "
    "breast and a handful of spinach. Bake 12 minutes at 240\u00b0C until "
    "the cheese bubbles and the crust blisters. One whole kilo, about "
    "150 g protein, roughly 37 g a quarter, from shop-bought ingredients "
    "in one tray, in one home oven, tonight."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate (RULES: /output/entry.txt must be UTF-8 text of 1-600 chars,
    # not only whitespace).
    assert 1 <= len(text) <= 600, f"entry must be 1-600 chars, got {len(text)}"
    assert text and not text.isspace()
    # The pitch must stay on the 1 kg high-protein pizza throughout:
    # every required element is named, so check the keywords are present.
    # ("kilo" covers the "ONE KILO" headline; the gate counts characters,
    # so the headline spells the weight out instead of writing "1 kg".)
    lowered = text.lower()
    for keyword in ("1 kg", "protein", "pizza", "chicken", "mozzarella",
                    "flour", "yoghurt", "240"):
        assert keyword in lowered, f"entry is missing required element: {keyword}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
