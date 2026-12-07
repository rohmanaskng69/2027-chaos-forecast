#!/usr/bin/env python3
"""2027 Chaos Forecast — one-line entry for the make.fun bounty
u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.

The program writes a single original forecast line (at most 140
characters) to /output/entry.txt and prints exactly that line.
The line is a fixed string, so every run produces byte-identical
output: fully deterministic. It is 125 characters, inside the
140-character cap, and kept short on purpose: on an exact judge
tie the smaller text places first.

The forecast: one concrete scene (a dawn queue for eggs), one hard
number (a dozen eggs for a day's pay), and one quotable image (the
bank itself texting back that it is broke) — prices meeting credit.
"""

import os

FORECAST = (
    "In 2027, a dozen eggs costs a day's pay, the queue starts at "
    "4 a.m., and your bank texts back: 'insufficient funds - us too.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")
    print(FORECAST)


if __name__ == "__main__":
    main()
