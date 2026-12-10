#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke to /output/entry.txt: a washing machine that
holds a grudge and refuses to wash the narrator's lucky shirt until he
apologises for shrinking it three times — it kept the receipts.
"""

JOKE = (
    "My washing machine now refuses to wash my lucky shirt until I "
    "apologise for shrinking it three times — it kept the receipts."
)


def main() -> None:
    out_path = "/output/entry.txt"
    try:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(JOKE)
    except OSError:
        # Fallback only when /output is unavailable: relative write.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(JOKE)


if __name__ == "__main__":
    main()
