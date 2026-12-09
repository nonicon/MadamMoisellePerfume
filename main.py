"""A home recipe inspired by Madam Moiselle perfume.

Rebuilds the scent from its publicly listed notes as a short 'inspired by'
recipe and saves it to /output/entry.txt.
Uses only the Python standard library; no network access and no secrets.
"""

import os
import sys

# The recipe: 279 characters of UTF-8 text (gate: 1-280 characters).
# All fourteen public notes are named, with per-note drop proportions in
# 30 ml of alcohol, a four-week maceration step, and safety warnings.
# Total essential oil: 46 drops in 30 ml, about an 8% eau de parfum.
RECIPE = (
    "Madam Moiselle: orange 8, mandarin 4, bergamot 4, orange blossom 3, "
    "Turkish rose 5, jasmine 4, ylang ylang 3, mimosa 2, patchouli 3, "
    "white musk 2, vanilla 2, vetiver 2, tonka 2, opoponax 2 drops in "
    "30ml alcohol. Macerate 4 wks, shake daily. "
    "Patch-test; avoid sun; keep from kids."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
