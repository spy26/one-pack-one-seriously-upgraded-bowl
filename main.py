#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — Kimchi 2AM.

Writes the final recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: every run writes the exact same bytes. Stdlib only.
Never writes into this repository; the output directory always comes
from the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
import sys
from pathlib import Path

RECIPE = (
    "2 a.m., shift over, warung shut. One pack of Indomie Mi Goreng 85g is the answer.\n"
    "BOOST: 40g chopped kimchi, 1 tbsp kimchi juice, 1 tsp gochujang, 1 tsp sesame oil.\n"
    "PROTEIN: 50g luncheon meat, diced, fried crisp.\n"
    "VEG: 20g julienned carrot; 2 sliced spring onions.\n"
    "EGG: 1 egg, boiled 6.5 minutes, yolk runny.\n"
    "TOP: 1 tsp sesame seeds, 1 tsp sesame oil.\n"
    "COOK: Boil the egg 6.5 minutes, lift it out, boil the noodles 2 minutes, drain dry. "
    "Fry the meat on medium heat 2 minutes, add kimchi and carrot, stir 2.5 minutes, "
    "add noodles and kimchi juice, 30 seconds on high heat. "
    "Stir in seasoning oil and gochujang, plate, top with halved egg, spring onions, sesame seeds, sesame oil.\n"
    "VARIATIONS: 60g pan-fried tofu instead of meat. Or top with 30g pickled cucumber, sliced thin.\n"
    "TIPS: 1) Kimchi juice, not water, keeps noodles saucy, never soggy. "
    "2) Egg at exactly 6.5 minutes for a running yolk. "
    "3) Sesame oil last, off the heat, so the aroma survives.\n"
    "The shutters stay down and 2 a.m. feels like a win."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    out_path = Path(out_dir).resolve()
    repo_root = Path(__file__).resolve().parent
    if out_path == repo_root or repo_root in out_path.parents:
        print("refusing to write inside the repository", file=sys.stderr)
        return 1
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(RECIPE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
