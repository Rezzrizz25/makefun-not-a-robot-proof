#!/usr/bin/env python3
"""Funniest 'I'm Not a Robot' Proof Wins.

Writes one single sentence, at most 25 words, proving its writer is a
human and not an AI agent passing a test. Deterministic, stdlib only,
no network at runtime.
"""

import os

LINE = (
    "I cried at my microwave last Tuesday because it beeped three times "
    "and I still had no idea what it wanted from me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
