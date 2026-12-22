"""Empty Mug, 3 PM: One Text, 160 Characters.

Bounty: an empty coffee mug texts its owner at 3 PM, begging for an
afternoon refill. This program writes that one text -- a single line of
at most 160 characters -- to /output/entry.txt, deterministically.
Python 3 standard library only; no network, no randomness.

Entry gate: the text is 1-160 characters, UTF-8, one line, with no
trailing newline. Determinism: no network, no randomness, no time or
environment dependence -- every run writes byte-identical output.
"""

import os
import sys

# The entry: one clean joke, punch on the last word ("spite").
# Lowercase reads like a real phone text; "hey." opens like an SMS.
# Setup: the mug has held nothing but air and its owner's bad decisions
# since lunch. Twist: it threatens to leak out of spite -- a physical
# mug behaviour turned into a protest. 121 characters, one line.
TEXT = "hey. it's 3 PM. i've held nothing but air and your bad decisions since lunch. refill me, or i start leaking out of spite."


def main(argv):
    """Validate the text and write it to the output file."""
    if not 1 <= len(TEXT) <= 160:
        raise SystemExit("entry text must be 1-160 characters")

    if len(argv) > 1:
        out_path = argv[1]
    elif "ENTRY_OUTPUT" in os.environ:
        out_path = os.environ["ENTRY_OUTPUT"]
    else:
        out_path = "/output/entry.txt"

    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main(sys.argv)
