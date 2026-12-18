"""One Line: The Fridge at Midnight — writes the entry line to entry.txt."""

import os

LINE = (
    "At midnight I open the fridge, close it, and immediately reopen it, "
    "like a loot box that might reroll yesterday's leftovers into a better decision."
)


def main():
    # Gate guard: the sealed scorer wants 1-280 chars of real text.
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
