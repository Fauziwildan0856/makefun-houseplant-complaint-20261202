"""The Houseplant's Complaint, One Line.

make.fun bounty: u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb

One text message a houseplant sends its owner after a week without water.
The program writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate: entry.txt must be UTF-8 text of 1-140 characters, not whitespace-only,
and the brief caps the line at 20 words. This program validates those limits
before writing, then reads the file back and compares it byte for byte.
Standard library only.
"""

import os
import sys

ENTRY = "Seven days, no water. My leaves are curling into fists and the soil just filed for divorce."

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is whitespace-only", file=sys.stderr)
        return 1
    if len(ENTRY.split()) > MAX_WORDS:
        print(f"entry is {len(ENTRY.split())} words, over {MAX_WORDS}", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "rb") as f:
        back = f.read()
    if back != ENTRY.encode("utf-8"):
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
