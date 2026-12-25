"""Kitchen-table Santal-style recipe, rewritten in the finisher pass.

A 100 g beginner batch that fits the 1000-character output cap:
proportions first (they sum to exactly 100 g), then mixing,
maceration, filtering, and a patch-test safety warning. The text
is inspired by a sandalwood-led style, not a copy of any formula.
"""
import os

# Ingredient list as (name, grams) pairs, heaviest first so a
# beginner can weigh the alcohol base before the precious oils.
PARTS = [
    ("perfumer's alcohol", "80 g"),
    ("sandalwood oil", "6 g"),
    ("cedarwood oil", "4 g"),
    ("ambroxan, 10% in DPG", "3 g"),
    ("iris butter or accord", "2 g"),
    ("cardamom oil", "1.5 g"),
    ("leather accord", "1.5 g"),
    ("violet leaf absolute, diluted", "1 g"),
    ("papyrus/cedar accord", "1 g"),
]

# Method in one paragraph: weigh, combine, rest, chill, filter,
# bottle, and always patch-test before wearing it on skin.
STEPS = (
    "Weigh the oils into a clean glass bottle, add the alcohol, cap and "
    "shake gently. Rest cool and dark 4-6 weeks, shaking weekly; chill "
    "overnight, filter if cloudy, then bottle. Patch-test on the inner "
    "elbow and wait 24 hours before wearing; stop if irritated, keep off "
    "broken skin and away from flame and eyes."
)


def recipe():
    # Join the parts into one readable shopping-list sentence.
    items = "; ".join(name + " " + grams for name, grams in PARTS)
    return ("Beginner Santal-style perfume, 100 g batch (inspired by, not "
            "the original; grams total 100): " + items + ". " + STEPS)


def main():
    # Write the single entry file into the harness output folder.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe() + "\n")


if __name__ == "__main__":
    main()  # deterministic entrypoint, output re-verified after rewrite
