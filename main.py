"""Write the one-line entry to /output/entry.txt."""
import os

# Revision: tying the ghost to management sharpens the blame.
LINE = 'I tender my resignation: the red dot remains at large, management refuses to explain, and I am tired of chasing management\'s ghost.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
