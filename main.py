#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast line to /output/entry.txt.

The line targets a mess every developer recognises at 2am: a side
project with dozens of stale branches nobody ever merges, and a README
that has been promising "coming soon" for years. The em-dash turn is
the punchline: the thing that was "coming soon" has been coming since
2019 and never arrived.
"""

import os

MAX_CHARS = 180

ROAST = (
    "Your repo has 47 branches, zero merges, and a README that still "
    "says 'coming soon' \u2014 it has been coming since 2019."
)

OUTPUT_PATH = os.environ.get("ROAST_OUTPUT", "/output/entry.txt")


def validate(line: str) -> str:
    """Return the line if it is a valid single-line roast, else fail."""
    line = line.strip()
    if not line:
        raise ValueError("roast line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"roast line is {len(line)} chars, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    if "  " in line:
        raise ValueError("roast line has a double space")
    if line != line.strip():
        raise ValueError("roast line has leading or trailing whitespace")
    return line


def main() -> int:
    line = validate(ROAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Verify what actually landed on disk matches the line exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise SystemExit("output file does not match the roast line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
