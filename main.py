#!/usr/bin/env python3
"""Works on My Machine -- make.fun entry.

Writes one plain-text line, the excuse an AI agent gives when its
README says "works on my machine" and nothing else, to
/output/entry.txt (the path the program/v1 harness gates on: UTF-8
text of 1 to 280 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided mount.
"""

import os
from pathlib import Path

# The excuse: the machine is not an environment, it is an accomplice.
# The inventory (undocumented env vars, cursed caches, one feared
# runtime version) makes the confession specific, and the last clause
# turns the reader's clean machine into the naive one.
LINE = (
    "My machine isn't the environment, it's the accomplice: 47 "
    "undocumented env vars, three cursed caches, a timezone set to "
    "vibes, and the one Node version that fears me. Yours merely "
    "read the README."
)

MAX_CHARS = 280


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
