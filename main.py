"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete Indonesian recipe to /output/entry.txt (the gate reads
that file: UTF-8 text, 1-1000 characters) and prints it to stdout.
Stdlib only, deterministic: the same recipe on every run.
"""

import os

RECIPE = (
    "AYAM BETUTU BALI \u2014 serves 4\n"
    "Whole chicken slow-roasted in banana leaf with Balinese base genep.\n"
    "Chicken 1.2kg. Paste: shallots 10, garlic 6, turmeric 40g, ginger 30g, "
    "galangal 30g, candlenuts 4, red chillies 5, lemongrass 2, shrimp paste "
    "1 tsp \u2014 pound everything to a smooth paste. Banana leaves 4, passed "
    "over a flame until pliable.\n"
    "Rub the paste inside and out and leave 30 minutes. Wrap the bird tight "
    "in the leaves, then in foil, seam-side down. Roast at 160\u00b0C for 2.5 "
    "hours, until a leg pulls clean off the bone.\n"
    "Rest 10 minutes, unwrap at the table. The steam smells of turmeric, "
    "lemongrass and smoke; the flesh is gold and falls apart. Serve with "
    "steamed rice and sambal matah \u2014 raw shallots, chillies, lime and hot oil."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(RECIPE) <= 1000, f"entry is {len(RECIPE)} chars, gate is 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
