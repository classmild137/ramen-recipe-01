#!/usr/bin/env python3
"""Write the one-line ramen recipe entry to /output/entry.txt."""

import os
import sys

ENTRY = (
    "Brown 1 tbsp butter with garlic and ginger, whisk in 2 tbsp miso, "
    "1 tbsp soy, 700ml hot chicken-shiitake stock, add 90-second ramen "
    "noodles, top with 6½-minute egg, corn, scallions, nori, lemon zest."
)


def main() -> None:
    # Gate guard: one sentence, one line, 1-200 characters.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    if len(sys.argv) > 1:
        out_path = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    else:
        out_path = "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
