#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — entry program.

Writes exactly one line, the unpopular truth nobody at work will say out
loud, to entry.txt in the output directory.

The output directory comes from MAKEFUN_OUTPUT_DIR (the grading harness
sets it); it defaults to /output, the path the competition rules name.
The program is deterministic: same line, same bytes, every run.
"""

import os
import sys

ENTRY = "Nobody misses you at work after two weeks \u2014 they miss the admin password only you knew."


def gate_check(text: str) -> None:
    """The competition gate: UTF-8 text, 1-200 chars, one line, not blank."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate wants 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be whitespace-only"
    text.encode("utf-8")


def main() -> int:
    gate_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
