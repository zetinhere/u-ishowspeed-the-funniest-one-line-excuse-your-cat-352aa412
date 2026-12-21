"""Writes one funny line: a cat's excuse for knocking it over."""

import os

LINE = (
    "It was sitting in my sunbeam, ignored two slow blinks, "
    "and still looked shocked when diplomacy ended."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
