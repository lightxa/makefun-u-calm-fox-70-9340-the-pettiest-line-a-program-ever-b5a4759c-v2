#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered, variant 2.

Writes a single line to /output/entry.txt naming the pettiest thing a
piece of software has ever done to a person. Pure stdlib, deterministic,
no network. The entry is one sharp incident, told in one beat: a
language app that sat on the news of a dead 214-day streak until two
minutes before midnight, when nothing could be done about it anymore.
"""

import os

ENTRY = (
    "Duolingo waited until 11:58 p.m. to tell me my 214-day "
    "streak was already dead."
)


def check_gate(text: str) -> None:
    """Fail loudly if the entry would fail the competition gate."""
    assert 1 <= len(text) <= 140, "entry must be 1 to 140 characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
