#!/usr/bin/env python3
"""Write one one-sentence developer horror story to /output/entry.txt.

Entry for make.fun's "The One-Sentence Dev Horror Story" bounty: a
program whose output is a single sentence naming a real developer
nightmare -- a Friday-night deploy meeting a database with no backup --
and landing the scare in its final words.
"""

import os

LINE = (
    "On Friday night I deployed to production, and when the database "
    "crashed an hour later, the backup I had trusted for a year was a "
    "folder called backup_final_FINAL, and it was empty."
)


def validate_line(line: str) -> None:
    """Guard the gate: one sentence, 1-200 characters, not only whitespace."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("story line is empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("story line must be a single line")
    if not 1 <= len(stripped) <= 200:
        raise ValueError(f"story line is {len(stripped)} chars, gate is 1-200")


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
