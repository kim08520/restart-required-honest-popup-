"""Write the brutally honest 'Restart Required to Install Updates' popup line.

The grader runs this program and reads /output/entry.txt: one plain-text
line of at most 199 characters.
"""

import os

LINE = "Restart now and lose your 40 unsaved tabs, your place in this document, and the last hour of work you swore you would save later."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
