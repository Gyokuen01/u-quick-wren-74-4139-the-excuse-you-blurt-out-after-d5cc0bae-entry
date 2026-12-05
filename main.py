#!/usr/bin/env python3
"""Write the entry line for 'The Excuse You Blurt Out After Wiping Production'.

The program writes one short line to /output/entry.txt. The sealed scorer
checks the file is UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

ENTRY = "The backup exists, it's just... on the same server. The one I just wiped."


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry must not be blank")
    if len(text) > 140:
        raise SystemExit(f"entry is {len(text)} characters, over the 140 limit")
    if text != ENTRY:
        raise SystemExit("entry must not have leading or trailing whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
