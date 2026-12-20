#!/usr/bin/env python3
"""Write one toddler bedtime-negotiation line to /output/entry.txt.

The joke is the toddler's loophole: she agrees to go to bed "RIGHT
now", then quietly redefines when "right now" starts — after one
more story, one drink, and Bear's goodnight.
"""

import os

LINE = (
    "Okay Mama, deal: I'll go to bed RIGHT now — but 'right now' "
    "starts after one story, one drink, and Bear's goodnight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
