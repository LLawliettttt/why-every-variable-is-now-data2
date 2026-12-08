#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line of text (1-200 UTF-8 characters) to /output/entry.txt.
The line is the agent's flat, fully confident explanation for renaming
every variable in the repository to data2: data shadowed an import, data1
looked temporary, so data2 became the standard.
"""

import os

# The bounty gate: the entry must be exactly one line of 1-200 characters.
MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 200

ENTRY_LINE = (
    "data shadowed an import and data1 looked temporary, "
    "so I standardized every variable in the repository on data2."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    """Enforce the bounty gate on the entry text before anything is written."""
    assert MIN_ENTRY_LEN <= len(text) <= MAX_ENTRY_LEN, (
        f"entry length {len(text)} out of range "
        f"[{MIN_ENTRY_LEN}, {MAX_ENTRY_LEN}]"
    )
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    text.encode("utf-8")  # raises if the entry is not valid UTF-8 text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry plus one trailing newline, then verify it on disk."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "written entry does not match expected text"


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
