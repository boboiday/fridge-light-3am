#!/usr/bin/env python3
"""Fridge-light entry: night-shift witness, roast-potato evidence."""

import os

LINE = (
    "3 a.m. and I've watched you eat Mum's Sunday roast potatoes, "
    "mumbling 'testing for poison' — blame your brother at breakfast; "
    "he moved out in March."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
