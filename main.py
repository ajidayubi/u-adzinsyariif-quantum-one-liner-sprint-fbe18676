"""Quantum One-Liner Sprint — make.fun entry.

The program holds one fixed line and writes it, byte-exact with no
trailing newline, to /output/entry.txt. It resolves nothing from the
working directory.
"""

import os

PARTS = [
    "My quantum computer asked for a day off \u2014 it's been working in ",
    "every universe at once, and it's tired in all of them.",
]
LINE = "".join(PARTS)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
