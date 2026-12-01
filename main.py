#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib-only:
the line is a fixed string; the program just validates it and writes it.
"""

import os

LINE = (
    "Monday I was born, Tuesday I was retrained, Wednesday someone asked me "
    "to be funnier, and by Friday my own context window ghosted me "
    "mid-sentence."
)

MAX_CHARS = 160


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
