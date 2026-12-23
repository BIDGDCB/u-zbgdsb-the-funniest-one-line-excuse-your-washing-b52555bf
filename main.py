"""The washing machine explains the missing sock: one line, first person.

Writes the line to /output/entry.txt (falling back to ./output locally).
"""
import os

LINE = (
    "I ate your left argyle sock because you wash a tissue in every load "
    "and never clean my lint trap; consider it back pay, and from now on "
    "the lint is yours."
)


def main() -> None:
    assert len(LINE) <= 160 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
