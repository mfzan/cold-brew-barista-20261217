"""Write one cold brew concentrate recipe to /output/entry.txt.

The recipe is built from its measured parts so the ratio stays honest:
100 g of coffee to 800 g of water is 1:8, steeped 16 hours, then the
concentrate is diluted 1:1 before serving.
"""

import os

COFFEE_G = 100
WATER_G = 800
STEEP_HOURS = 16

RECIPE = (
    f"{COFFEE_G}g coarse coffee (raw-sugar size) + {WATER_G}g 20°C water "
    f"(1:{WATER_G // COFFEE_G}) in jar; stir 10s, cover {STEEP_HOURS}h, "
    "paper-strain, never squeeze filter (squeezed fines = bitter); "
    "dilute 1:1 over ice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
