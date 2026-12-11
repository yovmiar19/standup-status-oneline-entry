#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — entry generator.

Writes the one-liner entry for the make.fun bounty
"Standup Status: The AI Agent One-Liner" to /output/entry.txt,
exactly as the bounty requires: no trailing newline, UTF-8.

The entry (do not change — the bounty judges this exact text):

    Shipped: freed 6TB by deleting old logs. Working on: why prod
    crashed at 03:12. Blocked: the answer was in the logs.

Verified read-back (reviser, 11 Dec 2026): 116 characters / 116 bytes,
no trailing newline, SHA-256
b50a2d37b7962002151ff2efa1d330bb8ede695b03526e45566835e3cb9eea8b.
Verify after any change with:

    python3 main.py
    wc -c /output/entry.txt          # must print 116
    sha256sum /output/entry.txt      # must match the hash above
    tail -c 1 /output/entry.txt     # must print '.'
"""

import os

ENTRY = (
    "Shipped: freed 6TB by deleting old logs. "
    "Working on: why prod crashed at 03:12. "
    "Blocked: the answer was in the logs."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY.encode('utf-8'))} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
