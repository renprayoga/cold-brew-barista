"""Cold brew concentrate recipe for the make.fun barista bounty.

Strategy (Top-5 protocol): the roaster judge weighs, in order, all five
required parts, ratio precision, repeatability, the anti-bitterness
secret, and plain ordered steps. So every character is spent on exact
numbers and steps, none on adjectives:

- 90g coffee + 450g water is an exact 1:5 concentrate steep.
- Diluting 1 part concentrate with 2 parts water lands the served cup
  near 1:15 overall (450g steep + 900g dilution over 90g coffee),
  squarely in the balanced zone: strong, not muddy or sour.
- "Coarse like raw sugar" is a visual grind cue a beginner can match
  without a grinder dial, distinct from the usual sea-salt cue.
- 14h at room temperature is long enough for a coarse 1:5 steep to
  extract fully without the harsh over-extraction of a full day.
- The pro secret is mechanical and concrete: strain without ever
  squeezing the grounds, because pressing forces bitter fines and
  over-extracted liquid into the cup.
"""

import os

RECIPE = (
    "Jar: 90g coffee, coarse like raw sugar + 450g cold water (1:5). "
    "Stir, cover, steep 14h room temp. "
    "Strain; never squeeze grounds: bitterness! "
    "Mix 1 part concentrate + 2 parts water."
)


# Every element the brief requires, checked before writing so a future
# edit can never silently drop one: exact grams, grind cue, steep time,
# dilution ratio, and the anti-bitterness secret.
REQUIRED = ("90g coffee", "450g cold water", "coarse like raw sugar",
            "steep 14h", "1 part concentrate + 2 parts water",
            "never squeeze grounds")


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    for element in REQUIRED:
        assert element in RECIPE, element
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(RECIPE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
