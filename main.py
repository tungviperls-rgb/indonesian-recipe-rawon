#!/usr/bin/env python3
"""Rawon — East Javanese black beef soup (Surabaya).

Writes one complete Indonesian recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
and prints it to stdout.
"""

import os

RECIPE = """One bowl of Rawon: beef simmered in an ink-black keluak broth that tastes of earth, spice, and slow patience — ladle it steaming over hot rice and one spoonful explains East Java.

Rawon (Surabaya, East Java) — serves 4

Ingredients: 500 g beef shank, cubed; 3 keluak nuts, soaked overnight, flesh scooped out; 6 shallots; 4 garlic cloves; 2 cm galangal; 2 cm turmeric; 3 candlenuts; 1 tsp coriander; 1/2 tsp cumin; 2 bay leaves; 2 kaffir lime leaves; 1 lemongrass stalk, bruised; 1.2 L water; salt, sugar, oil.

Method: 1. Blend keluak flesh, shallots, garlic, galangal, turmeric, candlenuts, coriander, and cumin into a smooth paste. 2. Fry paste in oil 5 minutes until fragrant and dark. 3. Add beef, bay leaves, lime leaves, and lemongrass, then pour in water. 4. Simmer covered 90 minutes until beef is tender and broth is black and rich; season with salt and a pinch of sugar. 5. Serve hot over steamed rice with bean sprouts, salted egg, and sambal.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
