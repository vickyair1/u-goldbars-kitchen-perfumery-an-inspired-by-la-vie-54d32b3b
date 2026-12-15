"""Write the Kitchen Perfumery recipe entry to /output/entry.txt."""

import os

LINES = (
    "Sweet Iris Kitchen Perfume - original inspired-by La Vie Est Belle, "
    "not its formula. 30.0 g, 20% strength.",
    "Fragrance oils (6.0 g) - Top: pear 0.60 g, blackcurrant 0.45 g. "
    "Heart: iris 0.90 g, jasmine 0.60 g, orange blossom 0.45 g. "
    "Base: praline 1.20 g, vanilla 0.75 g, patchouli 0.60 g, "
    "tonka bean 0.45 g. Perfumer's alcohol 96%: 24.0 g (30.0 g total).",
    "1) Tare a clean glass spray bottle on a 0.01 g scale; add base, "
    "heart, then top oils; swirl 30 seconds. 2) Add alcohol, cap, shake "
    "1 minute. 3) Macerate sealed, dark, 14 days, shaking daily in "
    "week 1; label the date. 4) Rest 2 days. Wears as pear-blackcurrant "
    "first, powdery iris-jasmine-orange blossom next, sweet "
    "praline-vanilla-patchouli-tonka last.",
    "Patch test: dab one drop inside elbow, wait 24 hours; do not wear "
    "if red or itchy.",
)

TEXT = "\n".join(LINES)


def main() -> None:
    if not 1 <= len(TEXT) <= 800:
        raise ValueError(f"entry must be 1-800 chars, got {len(TEXT)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
