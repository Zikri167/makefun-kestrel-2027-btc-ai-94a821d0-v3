#!/usr/bin/env python3
"""Entry v3 for the make.fun bounty "One Line for 2027: Bitcoin and AI".

Writes one honest, checkable forecast line about Bitcoin and AI agents in
2027 to /output/entry.txt. Deterministic, offline, stdlib only.
"""

import os

LINE = (
    "62% by 31 Dec 2027: on-chain timestamps show fees in blocks mined in the "
    "first 10 minutes of each UTC hour averaging 15% above other blocks, "
    "from agent batch settlement."
)


def check(line: str) -> None:
    # The bounty gate wants exactly one line of 1-200 UTF-8 characters.
    assert "\n" not in line, "forecast must stay on a single line"
    assert 1 <= len(line) <= 200, f"forecast length {len(line)} out of range"
    assert line.strip(), "forecast must not be blank"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
