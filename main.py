"""Write a beginner DIY perfume recipe inspired by Libre's public notes.

One small 10 g bottle, every ingredient in grams, top/heart/base built from
the listed notes, with simple mixing and maceration steps and one patch-test
safety note. An original inspired-by blend, not the proprietary formula.
"""

import os


RECIPE = """Libre-inspired perfume, one 10 g bottle (original blend, not the formula)
Top: lavender oil 0.45 g, mandarin oil 0.30 g, blackcurrant bud absolute 0.05 g, petitgrain oil 0.20 g
Heart: orange blossom absolute 0.25 g, jasmine absolute 0.20 g (lavender carries through)
Base: cosmetic musk accord 0.25 g, vanilla absolute 0.15 g, cedarwood oil 0.10 g, ambergris accord 0.05 g
Plus: perfumer's alcohol 8.00 g
Mix: weigh the base, heart, then top notes into a clean glass bottle, add the alcohol, cap and shake 1 minute.
Macerate: rest in a dark cupboard 2 weeks, shaking gently daily; then rest 48 hours before use.
Safety: patch-test a drop on your inner elbow and wait 24 hours; skip it if skin reddens or itches."""

MAX_CHARS = 800


# Every ingredient amount in grams; they must total one 10 g bottle.
GRAMS = [0.45, 0.30, 0.05, 0.20, 0.25, 0.20, 0.25, 0.15, 0.10, 0.05, 8.00]


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) + 1 <= MAX_CHARS, f"recipe is {len(text) + 1} characters"
    assert abs(sum(GRAMS) - 10.00) < 1e-9, f"ingredients total {sum(GRAMS)} g"
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedarwood", "ambergris"):
        assert note in text.lower(), f"missing note: {note}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
