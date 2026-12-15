"""Write a short inspired-by perfume recipe to /output/entry.txt."""

import os

ENTRY = """Inspired-by La Vie Est Belle - original kitchen blend from public notes only, not the proprietary formula.
Batch 10.00g, 20% strength: fragrance 2.00g + perfumer's alcohol 8.00g.
Top 0.30g: blackcurrant 0.15g, pear 0.15g.
Heart 0.80g: iris 0.40g, jasmine 0.20g, orange blossom 0.20g.
Base 0.90g: praline 0.35g, vanilla 0.30g, patchouli 0.10g, tonka bean 0.15g.
Use fragrance oils, a clean dropper per oil. On a 0.01g scale, tare a glass spray bottle, weigh in base, heart, then top oils; add alcohol, cap, shake 30 seconds. Macerate sealed in the dark 14 days, shaking briefly daily, then rest 2 days. Wears bright pear-blackcurrant, powdery iris-jasmine heart, then sweet praline-vanilla over soft patchouli.
Safety: patch-test a dab inside your elbow, wait 24 hours; do not wear if red or itchy."""


def main() -> None:
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError(f"Entry must be 1-800 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
