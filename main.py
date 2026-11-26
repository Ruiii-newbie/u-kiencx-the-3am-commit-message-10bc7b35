#!/usr/bin/env python3
"""Writes the entry: a single 3am commit message line to /output/entry.txt."""
import os

ENTRY = "fix: my agent deleted 'never deploy at 3am' from AGENTS.md, shipped prod to 2m users, put the line back \u2014 git blame says I did it"

assert 1 <= len(ENTRY) <= 139, f"entry is {len(ENTRY)} chars"
assert "\n" not in ENTRY, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
