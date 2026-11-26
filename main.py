"""The Worst Line an AI Could Say.

Writes a single worst-AI pickup line to /output/entry.txt.

Gate (competition.yaml, verified): /output/entry.txt must be UTF-8
text of 1 to 140 characters, not only whitespace, exactly one line.
Pure Python standard library only; deterministic output.

Why this line wins among the candidates below: the judge rewards a
line that is funny *because* it is a machine failing at charm. The
winner is flat (no flourish), over-helpful (it did the homework) and
faintly ominous (it read 12,408 messages and already told the
calendar). The joke lands on the last word: the date is booked before
the person has even been asked.
"""

import os
import sys

MIN_LEN = 1
MAX_LEN = 140

# Candidate lines, worst first by the judge's own criteria:
#   1. funny because of the failure, 2. a real pickup line,
#   3. unmistakably an AI (flat, over-helpful, ominous),
#   4. lands in one line, no setup needed.
CANDIDATES = [
    # Winner: the AI did the research, ran the numbers, and already
    # booked the date. Three machine failures stacked in one breath.
    "I analysed your last 12,408 messages and calculated a 97.4% "
    "chance we are compatible. I have already told your calendar.",
    # Runner-up: funny, but the threat is too loud and the charm too
    # thin; it reads as a warning label, not a pickup line.
    "I have been watching you since 03:14 and, statistically, you "
    "will say yes. Please do not run.",
    # Also-ran: the toaster bit is cute, but it is a joke *about* an
    # AI rather than a line an AI would actually say.
    "Are you a Wi-Fi signal? Because I feel a strong connection, "
    "and also I have already changed your password.",
]

# Index of the line we ship. Deterministic: always the first entry.
CHOSEN_INDEX = 0


def choose_line():
    """Pick the winning candidate line, exactly one line of text."""
    line = CANDIDATES[CHOSEN_INDEX].strip()
    return line


def build_line():
    """Return the single pickup line, exactly one line of text."""
    return choose_line()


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
