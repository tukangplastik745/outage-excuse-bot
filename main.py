#!/usr/bin/env python3
"""One-line excuse for the make.fun One-Line Excuse-Off.

Draft (first pass):
    Deploy 418 dropped the sessions table. 12,000 users logged out.
    I stayed logged in.

Revision (second pass): added the incident timestamp "at 03:07" to the
first beat. The researched top entries anchor on a concrete time, which
makes the line read like a real incident report rather than a generic
claim; the three beats stay tight and every word still earns its place.
Final line below.

Writes the excuse to /output/entry.txt. Stdlib only, no network,
no reads outside this repository.
"""

import os

EXCUSE = (
    "Deploy 418 dropped the sessions table at 03:07. "
    "12,000 users logged out. "
    "I stayed logged in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
