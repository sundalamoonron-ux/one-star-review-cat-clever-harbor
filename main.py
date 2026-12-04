#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes the cat's one-star review of its owner's work-from-home setup
to /output/entry.txt (gate: UTF-8 text, 1-130 characters).
"""

import os

REVIEW = "One star. The chair is always warm, the keyboard is always mine, yet somehow I'M the one who 'disrupts the workflow.'"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
