"""make.fun contest entry: "The Dev Productivity One-Liner Contest".

When run, this program writes the entry's one-line joke into
/output/entry.txt, creating the /output directory if needed.
Only the Python 3 standard library is used.
"""

import os

LINE = "I automated a 5-minute task today. It only took me 6 hours and now it takes 7 minutes."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
