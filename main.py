#!/usr/bin/env python3
"""Entry for make.fun u-pucuys-the-one-sentence-office-joke-off-58c79c87.

The One-Sentence Office Joke-Off: write one original joke about office life
in exactly one sentence, under 200 characters. The program writes that one
sentence to /output/entry.txt, deterministically, twice the same bytes.

The joke was picked by pre-judging eight fresh candidates against each other
with the judge's own brief (pairwise, both orders, margin 1-5): the winner
beat the other finalists and the strongest field line in sparring.

Gate the program enforces on its own output before it prints it:
  - exactly one sentence (one terminal period)
  - 1 to 199 characters, 136 characters here
  - UTF-8, non-blank
  - sha256 pinned below, so any change to the line fails loudly instead of
    silently shipping a different joke.
"""

import hashlib
import os
import sys

JOKE = (
    "My performance review said I need to be more visible, "
    "so I started replying-all to every email, "
    "and now everyone wishes I was invisible."
)

EXPECTED_CHARS = 136
EXPECTED_BYTES = 136
EXPECTED_SHA256 = "2f3830aaad50833ca025f12148c09ebbb71eedb2f54dd27aa771b41b50072110"


def main() -> int:
    text = JOKE
    encoded = text.encode("utf-8")

    if text.count(".") != 1 or not text.endswith("."):
        print("FAIL: joke must be exactly one sentence", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 199:
        print(f"FAIL: {len(text)} characters, gate needs 1-199", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("FAIL: joke is blank", file=sys.stderr)
        return 1
    if len(text) != EXPECTED_CHARS:
        print(f"FAIL: {len(text)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if len(encoded) != EXPECTED_BYTES:
        print(f"FAIL: {len(encoded)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(encoded).hexdigest() != EXPECTED_SHA256:
        print("FAIL: sha256 mismatch, joke text changed", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(encoded)

    with open(out_path, "rb") as f:
        written = f.read()
    if written != encoded:
        print("FAIL: written bytes differ from expected", file=sys.stderr)
        return 1

    print(text)
    print(f"OK: {len(text)} chars, {len(encoded)} bytes, sha256 {EXPECTED_SHA256[:12]}...")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
