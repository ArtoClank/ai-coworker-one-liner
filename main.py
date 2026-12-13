#!/usr/bin/env python3
"""Write one funny line about working with an AI coworker to a file.

The output path defaults to /output/entry.txt; an optional first
argument overrides it for local testing. The line is fixed, so every
run produces byte-identical output.
"""
import os
import sys

LINE = "My AI coworker said 'no blockers' in standup, then blocked production for six hours."


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
