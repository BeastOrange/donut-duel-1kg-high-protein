import os
from pathlib import Path

RECIPE = """Golden Cloud Donuts — 1 kg high-protein flour.

DOUGH: 1000g high-protein flour, 480g warm milk (38°C), 120g sugar, 2 eggs (100g), 80g soft butter, 15g salt, 10g instant yeast.

1. Mix flour, yeast, sugar, salt. Add milk and eggs; knead 8 min. Add butter; knead 8 min more until smooth. Rest 10 min.
2. Cover; proof 60–75 min at 26–28°C until doubled.
3. Roll 1.5cm thick; cut 8cm rings. Proof 30–40 min until puffy; poke test: springs back slowly.
4. Fry at 175–180°C, 60–75 seconds a side, until deep golden. Drain on a rack 2 min.

TOPPINGS: (1) Vanilla glaze: 150g icing sugar, 3 tbsp milk, 1 tsp vanilla — dip warm donuts. (2) Cinnamon sugar: 100g sugar + 2 tsp cinnamon — toss warm donuts.

TIPS: (1) Keep oil at 175–180°C; cooler oil makes greasy donuts; hotter oil burns the outside, leaving the inside raw. (2) Never over-proof the cut rings — they collapse and soak up oil. (3) Fry 3–4 at a time so oil stays hot; rest dough 10 min after kneading so strong flour relaxes and stays soft."""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
