"""Write the cat's one-line resignation to /output/entry.txt.

Format confirmed from the kit rules: one funny line, at most 200
characters. The cat resigns like a burnt-out employee: the red dot
was never catchable, and management never explained why.
"""

import os

# Revision: tying the ghost to management sharpens who is to blame.
LINE = (
    "I tender my resignation: the red dot remains at large, management "
    "refuses to explain, and I am tired of chasing management's ghost."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
