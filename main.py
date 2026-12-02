#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one line: the excuse a microwave gives when the food comes out
cold but the plate has been turning the whole time.
"""

import os

LINE = "My magnetron called in sick, so I just spun your soup around and hoped you wouldn't notice."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
