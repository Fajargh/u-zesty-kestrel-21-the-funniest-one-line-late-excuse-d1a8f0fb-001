"""Wrong Feet, Full Circle - a single-sentence excuse for being late."""

import os

ENTRY = (
    "Sorry I'm late — I put my shoes on the wrong feet, walked in "
    "circles for ten minutes, and arrived exactly where I started."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
