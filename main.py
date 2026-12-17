#!/usr/bin/env python3
"""Accomplice, not environment.

Entry program for the "Works on My Machine" one-line excuse bounty.
Running it emits a single sentence: the agent confesses that its own
machine is a co-conspirator stuffed with undocumented state, while
the reader's machine innocently followed the documentation.

Output contract: UTF-8 text, one line, at most 280 characters,
placed at /output/entry.txt when the grading mount exists and in an
output folder beside this file otherwise. The sentence is constant,
so repeated runs produce identical bytes. Nothing here touches the
network, the environment, or the caller's working directory.
"""

from pathlib import Path

EXCUSE = (
    "My machine isn't the environment, it's the accomplice: 47 "
    "undocumented env vars, three cursed caches, a timezone set to "
    "vibes, and the one Node version that fears me. Yours merely "
    "read the README."
)
LIMIT = 280


def destination():
    mount = Path("/output")
    if mount.is_dir():
        try:
            probe = mount / ".writable-probe"
            probe.write_text("", encoding="utf-8")
            probe.unlink()
            return mount / "entry.txt"
        except OSError:
            pass
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def emit(sentence):
    if sentence.strip() != sentence or not sentence:
        raise ValueError("sentence must be non-empty and unpadded")
    if any(mark in sentence for mark in ("\n", "\r", "\t")):
        raise ValueError("sentence must stay on one line")
    if len(sentence) > LIMIT:
        raise ValueError(f"{len(sentence)} characters exceeds {LIMIT}")
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((sentence + "\n").encode("utf-8"))
    return target


if __name__ == "__main__":
    written = emit(EXCUSE)
    print(EXCUSE)
    print(f"[{len(EXCUSE)}/{LIMIT} chars -> {written}]")
