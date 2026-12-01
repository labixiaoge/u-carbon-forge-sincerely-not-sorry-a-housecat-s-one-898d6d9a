"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's single-sentence apology to /output/entry.txt
(or $ENTRY_OUTPUT when set, for local verification).

Deterministic: no input, no randomness, no network, no time.
The output is one fixed sentence, byte-identical on every run.
"""

import os

# The single sentence is built as apology + blame-shift + shrug: the cat
# admits the coffee spilled, then argues the mug was trespassing in its
# sunbeam, so the keyboard was only collateral damage. One line, one paw.
LINE = (
    "I'm sorry the coffee drowned your keyboard, but the mug had been "
    "squatting in my sunbeam since breakfast, so I evicted it with one "
    "paw and the keyboard was merely collateral damage."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
