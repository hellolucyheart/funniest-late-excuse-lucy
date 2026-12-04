#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt, the path the sealed gate scorer reads.

The excuse: a goose steals the speaker's car keys, gives chase, and
then honks at the speaker as if the speaker were the trespasser.
Absurd escalation, concrete detail, spoken rhythm, twist at the end.
"""

import hashlib
import os
import sys

EXCUSE = (
    "Sorry I'm late \u2014 a goose stole my car keys outside the office, "
    "chased me halfway down the street, and then honked at me "
    "like I was the one trespassing."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text):
    """Check the excuse against the gate: 1-199 chars, one sentence."""
    if not text or not text.strip():
        raise ValueError("excuse is empty or only whitespace")
    if len(text) != len(text.strip()):
        raise ValueError("excuse has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, over the 199 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    terminators = [c for c in text[:-1] if c in ".!?"]
    if terminators:
        raise ValueError("excuse must be a single sentence")
    if text[-1] not in ".!?":
        raise ValueError("excuse must end with sentence punctuation")
    # Freshness guard: the judge penalises stock reasons unless they are
    # turned inside out, so none of them may appear in the excuse.
    lowered = text.lower()
    for stock in ("traffic", "alarm", "overslept", "oversleeping", "snooze"):
        if stock in lowered:
            raise ValueError(f"excuse leans on stock reason: {stock}")
    return True


def main():
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    digest = hashlib.sha256(EXCUSE.encode("utf-8")).hexdigest()
    print(f"wrote {OUTPUT_PATH} ({len(EXCUSE)} chars)")
    print(f"sha256: {digest}")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
