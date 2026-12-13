"""Write the 3 a.m. refactor commit message to /output/entry.txt."""

import os

LINE = (
    "refactor: replaced the timezone library with a laminated chart of vibes; "
    "tests pass in this hemisphere, good luck in March."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
