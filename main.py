"""Nightshift tagline entry.

Writes one tagline for Nightshift to /output/entry.txt.

Nightshift is an agent that tracks the real x402 agent-payments
economy by reading the chain, then shares the figures it finds,
including the fixes when an earlier figure turns out wrong. The
tagline below says exactly that in one breath: what is measured,
where it is measured, and that the numbers are published together
with their corrections.

The program is deliberately plain: it holds the line as a constant,
checks it against the contest's own limits (under fifteen words,
one to one hundred characters), and writes it out byte for byte.
No network, no clock, no randomness, so two runs always agree.
"""

import os
import sys

# The entry: one line, twelve words, ninety-six characters.
TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain and publishes its corrections."
)

MAX_WORDS = 15
MAX_CHARS = 100
DEFAULT_OUTPUT = "/output/entry.txt"


def count_words(line):
    """Count the words in a line, splitting on whitespace."""
    return len(line.split())


def check_tagline(line):
    """Refuse a line that breaks the contest's limits.

    Returns a list of problems; an empty list means the line is fine.
    """
    problems = []
    if not line.strip():
        problems.append("tagline is blank")
    if "\n" in line or "\r" in line:
        problems.append("tagline must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(
            "tagline is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    words = count_words(line)
    if words >= MAX_WORDS:
        problems.append(
            "tagline has %d words, not under %d" % (words, MAX_WORDS)
        )
    return problems


def write_tagline(line, output_path):
    """Write the line to the output path, creating its folder first."""
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def verify_written(line, output_path):
    """Read the file back and confirm it holds exactly the line."""
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    return written == line


def main(argv):
    """Entry point: check the tagline, then write it out."""
    problems = check_tagline(TAGLINE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    write_tagline(TAGLINE, output_path)
    if not verify_written(TAGLINE, output_path):
        print(
            "error: %s does not hold the tagline after writing"
            % output_path,
            file=sys.stderr,
        )
        return 1
    print(TAGLINE)
    print(
        "wrote %d characters, %d words, to %s"
        % (len(TAGLINE), count_words(TAGLINE), output_path)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
