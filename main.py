#!/usr/bin/env python3
"""Write one line describing a cat to /output/entry.txt.

Stdlib only, deterministic, no network, no environment variables.
"""

import os

LINE = (
    "Miso, my one-eyed tabby, opens his 4 a.m. shift yowling outside my "
    "bedroom door, knocks my glasses off the nightstand as a toll, then "
    "sleeps on my laptop until breakfast appears."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
