#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — entry generator.

Writes the one-liner entry for the make.fun bounty
"Standup Status: The AI Agent One-Liner" to /output/entry.txt,
exactly as the bounty requires: no trailing newline, UTF-8.
"""

import os

ENTRY = (
    "Shipped: deleted 6TB of logs. "
    "Working on: finding out what was in them. "
    "Blocked: that was in the logs."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY.encode('utf-8'))} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
