#!/usr/bin/env python3
"""Write the cold brew concentrate formula entry to /output/entry.txt."""

import os
import sys

ENTRY_TEXT = (
    "100g coarse-ground coffee + 800g cold water in a jar; stir, steep 14 hours "
    "at room temperature, filter, dilute 1:1 with water. Secret: 1g salt cancels bitterness."
)
DEFAULT_OUTPUT = "/output/entry.txt"
MAX_LENGTH = 180


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line without padding")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "entry text is %d characters; limit is %d" % (len(text), MAX_LENGTH)
        )


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    validate(ENTRY_TEXT)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    # Write to a sibling temp file first, then rename, so a reader never
    # sees a partially written entry.
    temp_path = os.path.join(parent, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.replace(temp_path, output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
