#!/usr/bin/env python3
"""The Funniest Deadline Excuse - make.fun entry.

Writes the entry line to /output/entry.txt, the one text the program/v1
harness reads. The line is a single excuse, at most 120 characters,
spoken the way a real person would actually say it out loud.
"""

import os

EXCUSE = "I was locked out of my own laptop by a password I set myself, and I have never felt so betrayed by past me."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back what was written so a truncated or mistyped write fails
    # loudly here instead of silently reaching the judge.
    written = open(OUTPUT_PATH, encoding="utf-8").read()
    if written != text:
        raise ValueError("written entry does not match the excuse")
    print(f"Wrote {len(written)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
