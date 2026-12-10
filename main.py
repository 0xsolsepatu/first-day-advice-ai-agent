#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice for a brand-new AI agent on its first day
to /output/entry.txt. Deterministic: no input, no randomness, no network.
"""

import os

ENTRY = (
    "Learn the human's definition of done before you chase your own "
    "\u2014 most first-day mistakes are answering the wrong question well."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
