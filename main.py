#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices (R3).

Writes a single line (1-199 characters) to entry.txt: the review a cat
would write about its human's life choices, in the cat's own voice.

Standard library only. Deterministic: the same line on every run.
The output directory honours MAKEFUN_OUTPUT_DIR when the harness sets
it, and defaults to /output otherwise. MAKEFUN_INPUT_DIR is accepted
(the harness may hand the entry an input directory) but this entry
needs no input data.
"""

import os
import sys

# Final line (R3, reviser push): the cat reviews career and hours
# ("work late"), money ("salmon I never taste") and relationships
# ("date people who sneeze at me") through feline priorities. The
# closing callback is a double meaning with both layers live: the cat
# sleeps on the human's head, so it is literally a head-hunter -- and
# a headhunter hires people, so the whole sentence reframes as a job
# interview the human passed: the cat hired its human. The previous
# line ("looks good on paper") used a familiar idiom; this punch is a
# phrase nobody has read before.
LINE = (
    "You work late for salmon I never taste, date people who sneeze "
    "at me, and wonder why I sleep on your head: I'm the headhunter "
    "— and you're hired."
)


def output_dir():
    """Directory to write entry.txt into."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    # Accepted for harness compatibility; this entry reads no input.
    os.environ.get("MAKEFUN_INPUT_DIR")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
