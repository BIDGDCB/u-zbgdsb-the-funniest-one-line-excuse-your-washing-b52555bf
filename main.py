"""The washing machine explains the missing sock: one line, first person.

Revision: the confession now itemises the grievances like an invoice --
a tissue in every load, a lint trap never cleaned -- so the stolen
argyle sock reads as payment collected, not a sock merely lost. The
punchline lands in the back half, where the machine presents the bill.

Writes the line to /output/entry.txt, falling back to ./output locally.
"""

import os

MAX_CHARS = 160

LINE = (
    "I kept your left argyle sock as payment for a tissue in every "
    "load and a lint trap never cleaned; the right one is collateral "
    "until you apologize."
)


def validate(line: str) -> str:
    """Enforce the brief: exactly one line, no wrapping quotes, <=160."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    return line


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output/entry.txt"


def main() -> None:
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(validate(LINE))


if __name__ == "__main__":
    main()
