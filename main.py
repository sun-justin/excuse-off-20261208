# SPDX-License-Identifier: MIT
"""One-line excuse for breaking production.

Writes a single deadpan excuse (max 180 characters) to /output/entry.txt.
Standard library only.
"""

import os

EXCUSE = (
    "The migration ran exactly as scheduled \u2014 3 a.m., production "
    "database, and the cache had already agreed, so technically nobody "
    "did anything wrong."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
