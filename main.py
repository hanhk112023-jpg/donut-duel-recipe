#!/usr/bin/env python3
"""Brown-butter glazed yeast donuts, sized to fit the 1000-char gate.

Exact grams, two timed rises, a frying temperature with a per-side
time, and a glaze mixed while the donuts drain — a beginner can cook
from this tonight without guessing a single amount.
"""
import os
import sys

RECIPE = (
    "Brown-Butter Glazed Donuts (12). Dough: 500g bread flour, 60g sugar, "
    "7g instant yeast, 8g salt, 240ml warm milk (40C), 2 eggs, 60g soft "
    "butter, 1 tsp vanilla. Mix all but butter 5 min; knead butter in, "
    "8 min, until smooth. Rise covered 60-75 min, until doubled. Roll "
    "1.5cm thick, cut 8cm rings, rest 30 min until puffy. Fry in neutral "
    "oil at 175C, 60-75 seconds per side, until deep golden; drain on a "
    "rack. Glaze: brown 80g butter until nutty, whisk with 240g powdered "
    "sugar, 3-4 tbsp milk, pinch salt, 1/2 tsp vanilla. Dip warm donuts "
    "once, let set 10 min. Crisp edge, pillowy middle, toffee glaze."
)
LIMIT = 1000  # the recipe itself runs 600 characters


def serve():
    assert len(RECIPE) <= LIMIT, "recipe must fit the character gate"
    text = " ".join(RECIPE.split())[:LIMIT].rstrip()
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(destination)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(destination, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        os.chmod(destination, 0o644)
    except OSError as err:
        print(f"entry write failed: {err}", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(serve())
