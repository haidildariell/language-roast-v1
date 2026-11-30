"""One-Line Language Roast: write a single roast line to /output/entry.txt."""

import os

LINE = "C hands you raw pointers the way a toddler hands you a loaded flamethrower inside a fireworks factory."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Best-effort fallback: still try the plain write once more.
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
