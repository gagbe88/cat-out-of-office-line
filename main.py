#!/usr/bin/env python3
"""Write one line of cat out of office comedy to /output/entry.txt."""

import os

ENTRY_LINE = (
    "Out of office until Sunday. My human is at the beach and the sitter has a "
    "list of rules. Rule four says no sleeping in the sink. I am in the sink, awake."
)


def resolve_output_directory():
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
        except OSError:
            continue
        if os.access(directory, os.W_OK):
            return directory
    raise SystemExit("no writable output directory")


def write_entry(directory):
    entry_path = os.path.join(directory, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY_LINE + "\n")
    return entry_path


def main():
    entry_path = write_entry(resolve_output_directory())
    print(ENTRY_LINE)
    print("characters:", len(ENTRY_LINE))
    print("written to:", entry_path)


if __name__ == "__main__":
    main()
