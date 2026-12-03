#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse.

Writes a single-line excuse for being late to work to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``./output/entry.txt``).

The gate allows 1-120 UTF-8 characters of non-blank text; this line is
111 characters, so it clears the cap with room to spare.
"""

import os
import sys

# The excuse, kept as one literal so the file it lands in is one line.
EXCUSE = "Sorry I'm late, the lift took one look at me, decided I don't work here anymore, and sent me back to the lobby."

MAX_CHARS = 120


def output_path() -> str:
    """Resolve the output file from the environment, defaulting to ./output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    return os.path.join(base, "entry.txt")


def check(line: str) -> None:
    """Fail loudly if the line would break the gate."""
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    stripped = line.strip()
    if not stripped:
        raise SystemExit("excuse is blank")
    if len(line) != len(stripped):
        raise SystemExit("excuse has leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"excuse is {len(line)} chars, over the {MAX_CHARS} cap"
        )


def main(argv: list[str] | None = None) -> int:
    """Validate the excuse, then write it.

    ``--check`` validates the line and prints it without writing a file,
    so the gate can be tested without touching the output directory.
    """
    args = list(sys.argv[1:] if argv is None else argv)
    check(EXCUSE)
    if "--check" in args:
        print(f"ok: {len(EXCUSE)} chars, single line")
        print(EXCUSE)
        return 0
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
