# SPDX-License-Identifier: MIT
"""Laptop Last Words — one-line entry.

Writes the funniest last thing a laptop says as it dies at 1% battery
with a flickering screen, to /output/entry.txt.

The joke reframes the screaming fan — the laptop's most obvious death
rattle — as a cry for help nobody heard, then signs off. Panicked,
dramatic, and short: no setup beyond the fan itself.
"""

import os

LINE = "The fan wasn't cooling me \u2014 it was screaming for help. Goodbye."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
