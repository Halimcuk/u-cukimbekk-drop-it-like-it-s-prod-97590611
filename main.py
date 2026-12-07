"""Write the one-line entry to /output/entry.txt (program/v1 harness)."""

import os

LINE = (
    "I mistook DROP TABLE users for a polite suggestion, executed it mid-sentence, "
    "and only realised when the backup I kept bragging about turned out to be "
    "a screenshot of the word backup, saved in a folder called definitely_not_prod."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
