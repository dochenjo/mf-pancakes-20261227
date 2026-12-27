# SPDX-License-Identifier: MIT
"""Write the one-line pancake recipe to /output/entry.txt.

Every element the brief asks for is in the single sentence, in cooking
order: the flour-to-buttermilk ratio, both leaveners (baking powder plus
soda against the buttermilk's acid), the rest, the pan heat, the bubble
cue for the flip, and one memorable trick (sparkling water folded in last,
so its bubbles survive to the pan).
"""

import os

LINE = (
    "Mix 2c flour:1½c buttermilk, 2tsp baking powder, ½tsp soda, "
    "1 egg, 2Tbsp butter, salt; rest 10min; medium-hot buttered "
    "pan, flip when bubbles pop and stay open; trick: soda-water "
    "splash last."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
