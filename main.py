"""One Word Monday — my Monday in a single word.

The word is "Déjàbrew": the Monday-morning feeling of having lived
this exact morning before, coffee in hand — déjà vu, brewed fresh.
The sealed gate requires the program to write one text of 1-16
characters to /output/entry.txt, so that is what this runner does:
exactly the word, no trailing newline, nothing else.
"""

import os

WORD = "Déjàbrew"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
