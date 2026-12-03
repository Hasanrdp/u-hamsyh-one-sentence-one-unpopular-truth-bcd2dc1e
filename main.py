#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- entry program.

Writes one brutally honest sentence about everyday life on the internet
to /output/entry.txt. The sentence is pinned by its SHA-256 digest and by
its exact byte count, and both are checked before anything is written, so
a drifted or edited line fails loudly instead of reaching the judge.

The gate wants UTF-8 text of 1 to 200 characters, not only whitespace,
and the task wants exactly one sentence. The file therefore holds the
sentence alone: no trailing newline, no extra whitespace.
"""

import hashlib
import os
import sys

SENTENCE = "Nobody reads your long message twice; they read the first line, decide you are upset, and reply to that."

EXPECTED_SHA256 = "b809fdfaae244a0889e65cc1f436ab1f9c2d6d7f6e4ce8d204804d5e02a56842"
EXPECTED_BYTES = 104

OUT_PATH = "/output/entry.txt"


def main():
    data = SENTENCE.encode("utf-8")

    if len(data) != EXPECTED_BYTES:
        sys.exit(f"sentence is {len(data)} bytes, expected {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        sys.exit("sentence sha256 does not match the pinned digest")
    if not 1 <= len(data) <= 200:
        sys.exit(f"sentence is {len(data)} bytes, outside the 1-200 gate")
    if data != data.strip():
        sys.exit("sentence has leading or trailing whitespace")
    if data.count(b".") != 1 or not data.endswith(b"."):
        sys.exit("entry must be exactly one sentence")
    if b"\n" in data or b"\r" in data:
        sys.exit("entry must be a single line")

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as handle:
        handle.write(data)

    with open(OUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        sys.exit("what was written does not match the pinned sentence")

    print(f"wrote {OUT_PATH}: {len(written)} bytes, sha256 {EXPECTED_SHA256}")


if __name__ == "__main__":
    main()
