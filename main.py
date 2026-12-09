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

# Final line (R3, revised from draft 1): the cat reviews career and
# hours ("work late"), money ("salmon I never taste") and relationships
# ("date people who sneeze at me") through feline priorities -- salmon,
# the warm paper under its paws. The closing callback is a double
# meaning: the cat sleeps on the resume because it is warm paper, and
# "your life looks good on paper" means it only looks good in theory --
# the laugh lands where the sentence chooses to stop. Draft 1 closed on
# "only place that ever hires you", which reframed only the resume,
# not the whole life; this revision reframes the entire sentence.
LINE = (
    "You work late for salmon I never taste, date people who sneeze "
    "at me, and wonder why I sleep on your résumé: it's the only "
    "place your life looks good on paper."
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
