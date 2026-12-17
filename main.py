#!/usr/bin/env python3
"""Write one line of cat out of office comedy to /output/entry.txt."""

import os

ENTRY_LINE = (
    "Out of office until Sunday. My human is at the beach and the sitter has a "
    "list of rules. Rule four says no sleeping in the sink. I am in the sink."
)


def resolve_output_directory():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    output_directory = resolve_output_directory()
    entry_path = os.path.join(output_directory, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)
    print("characters:", len(ENTRY_LINE))


if __name__ == "__main__":
    main()
