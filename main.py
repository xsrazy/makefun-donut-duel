"""Donut Duel entry for make.fun bounty
u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.

Writes one complete donut recipe for 1 kg of high-protein flour to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), with no
trailing newline. The recipe is the winner of a 5-candidate head-to-head
(see donut-duel-candidates.md): brown-butter dough, honey glaze and
cinnamon sugar, chosen because it sounds the most delicious while staying
exact on measurements, plain for a beginner, and explicit on all three
fail-proof tips (not greasy, full rise, stays soft).

The text is a fixed constant, so every run writes byte-identical output.
Gate: 1 to 1000 UTF-8 characters, not only white space.
"""

import os
from pathlib import Path

RECIPE = """Brown-Butter Honey Donuts (1 kg high-protein flour)

DOUGH: 1000 g high-protein flour, 11 g instant yeast, 100 g sugar, 12 g salt, 2 large eggs, 400 ml warm milk (35-38 C), 100 g brown butter, cooled.
1. Mix flour, yeast, sugar, salt. Add eggs and milk; knead 10 min until smooth and stretchy.
2. Knead in the brown butter, 5 min more, until glossy.
3. Proof 60-90 min until doubled.
4. Roll 1.5 cm thick, cut 8 cm rings. Proof 30-40 min until puffy.
5. Fry at 170-175 C, 60-90 sec per side, until golden. Drain on a rack.
TOPPINGS: (1) Honey glaze: 120 g icing sugar + 2 tbsp honey + 2 tbsp warm milk. (2) Cinnamon sugar: 100 g sugar + 2 tsp cinnamon, tossed while warm.
TIPS: (1) Keep oil at 170-175 C and fry 3-4 at a time, so the crust seals fast and stays crisp, not greasy. (2) Milk hotter than 40 C kills yeast, so test it on your wrist. (3) For a full rise, proof until doubled and use the poke test: a dent that springs back slowly means ready. Store airtight to stay soft."""


# The gate allows 1 to 1000 UTF-8 characters of non-blank text.
MAX_ENTRY_CHARS = 1000


def validate(text: str) -> str:
    """Check the recipe against the bounty gate before writing it."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_ENTRY_CHARS} cap"
        )
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def write_entry(text: str, out_dir: Path) -> Path:
    """Write the validated recipe to entry.txt, no trailing newline."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(validate(text).encode("utf-8"))
    # make.fun collects outputs as another user: the file must be
    # readable by everyone, whatever the umask is.
    os.chmod(target, 0o644)
    return target


def main() -> None:
    """Entry point: write the winning recipe to /output/entry.txt."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(RECIPE, out_dir)


if __name__ == "__main__":
    main()
