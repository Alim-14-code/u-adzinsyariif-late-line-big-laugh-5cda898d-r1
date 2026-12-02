"""Entry for make.fun competition u-adzinsyariif-late-line-big-laugh-5cda898d.

One short line: the funniest excuse for being late to work.
Writes the entry text to /output/entry.txt (no trailing newline).
"""

ENTRY = "The elevator held me hostage between floors, and my phone died before I could file a ransom note."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
