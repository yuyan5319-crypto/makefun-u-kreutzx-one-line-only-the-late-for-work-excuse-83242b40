#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest -- make.fun entry.

The program writes a single original, funny excuse for being late to work
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The excuse: the office lift takes one look at the speaker, decides they no
longer work here, and sends them back to the lobby. It names the lateness
and the workplace, lands its twist through an absurd escalation (a lift
acting as HR), stays sayable straight-faced at the office door, and avoids
the traffic / alarm clock / flat tyre routines entirely.
"""

import os
import sys

LINE = (
    "Sorry I'm late, the lift took one look at me, decided I don't work "
    "here anymore, and sent me back to the lobby."
)
MAX_CHARS = 120


def main() -> int:
    line = LINE

    # Self-validation gate, mirroring the contest gate: UTF-8 text of
    # 1 to 120 characters, not only white space, a single line.
    if not line or not line.strip():
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if line != line.strip():
        print("error: excuse has stray leading/trailing whitespace",
              file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: excuse is {len(line)} chars, over the "
              f"{MAX_CHARS} limit", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
