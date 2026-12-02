#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- make.fun entry.

Writes a single-line product review of being an adult to /output/entry.txt.
"""

import os

ENTRY = "Zero stars. I bought adulthood for the freedom and got a leaking tap, a tax form, and a Sunday night dread that starts Friday afternoon."
# 25 words, 136 characters -- inside the bounty's 25-word cap and 160-char gate.

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
