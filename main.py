"""Describe Your Cat in One Line.

Writes one line describing one specific cat to /output/entry.txt.
Pure stdlib, deterministic, no network, no input files.
"""

import os

LINE = (
    "My ginger tom has one torn ear, yowls at the fridge at 4 a.m., "
    "and steals the butter, then naps on the dog's bed like he pays rent."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
