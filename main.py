"""Write the entry's single line to /output/entry.txt.

The whole program is deliberately dependency-free: the joke is about
needing one more package, so shipping it with zero imports beyond the
standard library is part of the point.
"""

import os

LINE = (
    "Just one more dependency, please: I could write those three lines "
    "myself, but then the bug would be mine, and I already have 1,400 "
    "dependencies for that."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    # The gate counts characters of UTF-8 text; keep the encoded form
    # inside the same bound so no reader can measure it differently.
    if len(line.encode("utf-8")) > 200:
        raise ValueError("entry must encode to at most 200 UTF-8 bytes")
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
