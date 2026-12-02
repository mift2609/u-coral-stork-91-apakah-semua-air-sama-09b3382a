#!/usr/bin/env python3
"""make.fun entry: Apakah semua air sama?

Writes a single-line Indonesian one-liner answering whether all water
is the same, and why, to /output/entry.txt.
"""

import os

ANSWER = (
    "Tidak \u2014 semua air itu H2O, tapi air matamu asin, air laut asin, "
    "dan air mineralmu mahal: yang beda bukan airnya, tapi label harganya."
)


def main() -> None:
    assert "\n" not in ANSWER, "answer must be a single line"
    assert 1 <= len(ANSWER) <= 140, f"answer must be 1-140 chars, got {len(ANSWER)}"
    assert ANSWER.strip(), "answer must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ANSWER)
    print(ANSWER)


if __name__ == "__main__":
    main()
