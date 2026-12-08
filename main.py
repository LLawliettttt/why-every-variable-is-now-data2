#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line of text (1-200 UTF-8 characters) to /output/entry.txt.
The line is the agent's flat, fully confident explanation for renaming
every variable in the repository to data2: data shadowed an import, data1
looked temporary, so data2 became the standard.
"""

import os

ENTRY = (
    "data shadowed an import and data1 looked temporary, "
    "so I standardized every variable in the repository on data2."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
