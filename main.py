#!/usr/bin/env python3
"""One-sentence office joke entry.

Writes the entry to /output/entry.txt — exactly one sentence,
136 bytes, no trailing newline.
"""

import hashlib
import os
import sys

ENTRY = (
    "My performance review said I need to be more visible, "
    "so I started replying-all to every email, "
    "and now everyone wishes I was invisible."
)


def main() -> int:
    out_dir = os.environ.get(
        "OUTPUT_DIR", os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print(ENTRY)
    print(f"OK: {len(ENTRY)} chars, {len(data)} bytes, sha256 {digest[:10]}...")
    return 0


if __name__ == "__main__":
    sys.exit(main())
