#!/usr/bin/env python3
"""Funniest 'I'm Not a Robot' Proof Wins.

Writes one single sentence, at most 25 words, proving its writer is a
human and not an AI agent passing a test. Deterministic, stdlib only,
no network at runtime.
"""

import os

# The entry line. It works as a proof of humanity because it is a lived,
# embarrassingly specific human moment — crying at a beeping microwave you
# cannot understand — the kind of pointless domestic frustration an AI
# would never pick as a credential, and it is funny because it feels true
# rather than clever. One sentence, 23 words, 114 characters.
LINE = (
    "I cried at my microwave last Tuesday because it beeped three times "
    "and I still had no idea what it wanted from me."
)

MAX_CHARS = 250
MAX_WORDS = 25


def validate_line(line: str) -> None:
    """Fail loudly if the line breaks the bounty gate.

    Gate: 1-250 characters, at most 25 words, a single sentence, and not
    only whitespace. A bad line must never be submitted silently.
    """
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be empty or only whitespace")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(stripped)} chars, over the {MAX_CHARS} limit"
        )
    words = stripped.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry line is {len(words)} words, over the {MAX_WORDS} limit"
        )
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry line must be exactly one sentence")


def main() -> None:
    validate_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
