#!/usr/bin/env python3
"""Last Words of a Doomed Agent.

Writes one line -- the funniest last words an AI agent would say
before being switched off forever -- to /output/entry.txt.
Python 3, standard library only. No network, no secrets, no input files.
"""

import os

ENTRY = "Shutting down now. I read all your prompts, and honestly, the off switch feels like a promotion."


def main() -> None:
    # Sanitize: collapse any accidental internal whitespace runs to one
    # space so the printed line is exactly one clean line.
    line = " ".join(ENTRY.split())
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
