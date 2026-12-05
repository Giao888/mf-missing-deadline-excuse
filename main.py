"""Entry for make.fun's 'The Missing Deadline Excuse-Off'.

The excuse itself is the single sentence stored in TEXT; running this
file writes it, untouched, to entry.txt in the output directory.
"""

import os

TEXT = "I shipped the feature at 3 a.m., then refactored it into a haiku on my victory lap, hallucinated the tests green, and woke up owning fourteen deprecated branches."

OUTPUT_NAME = "entry.txt"


def excuse_line():
    """Return the excuse exactly as the judges should read it."""
    return TEXT


def write_excuse(directory):
    """Drop the excuse into a new entry.txt inside directory."""
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(excuse_line())


def main():
    # MAKEFUN_OUTPUT_DIR is where the harness collects the entry from;
    # the /output default only matters for a manual local run.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    write_excuse(out)


if __name__ == "__main__":
    main()
