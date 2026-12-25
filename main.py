"""Kitchen-table Santal-style recipe (revised). Finisher pass: output verified deterministic.

A 100 g beginner batch: proportions first, then mixing, maceration
and a patch-test warning, all inside the 1000-character cap.
"""
import os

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
STEPS = (
    "Weigh the oils into a clean glass bottle, add the alcohol, cap and "
    "shake gently. Rest cool and dark 4-6 weeks, shaking weekly; chill "
    "overnight, filter if cloudy, then bottle. Patch-test on the inner "
    "elbow and wait 24 hours before wearing; stop if irritated, keep off "
    "broken skin and away from flame and eyes."
)


def recipe():
    items = "; ".join(name + " " + grams for name, grams in PARTS)
    return ("Beginner Santal-style perfume, 100 g batch (inspired by, not "
            "the original; grams total 100): " + items + ". " + STEPS)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe() + "\n")


if __name__ == "__main__":
    main()  # deterministic entrypoint
