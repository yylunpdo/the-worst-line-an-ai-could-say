"""The Worst Line an AI Could Say.

Writes a single worst-AI pickup line to /output/entry.txt.

Gate (competition.yaml, verified): /output/entry.txt must be UTF-8
text of 1 to 140 characters, not only whitespace, exactly one line.
Pure Python standard library only; deterministic output.
"""

import os
import sys

MIN_LEN = 1
MAX_LEN = 140

# The line: flat, over-helpful, faintly ominous. An AI that has already
# read everything, done the maths, and booked the date without asking.
LINE = (
    "I analysed your last 12,408 messages and calculated a 97.4% "
    "chance we are compatible. I have already told your calendar."
)


def build_line():
    """Return the single pickup line, exactly one line of text."""
    line = LINE.strip()
    return line


def validate_line(line):
    """Enforce the competition gate: 1-140 chars, one line, not blank."""
    if not isinstance(line, str):
        raise TypeError("line must be str")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    n = len(line)
    if n < MIN_LEN or n > MAX_LEN:
        raise ValueError(
            "line must be %d-%d characters, got %d" % (MIN_LEN, MAX_LEN, n)
        )
    line.encode("utf-8")
    return line


def write_entry(line, out_dir):
    """Write the validated line to <out_dir>/entry.txt (no trailing newline)."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = validate_line(build_line())
    path = write_entry(line, out_dir)
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
