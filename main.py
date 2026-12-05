"""Publish the apology entry for the wrong-fix bounty.

The entry is a single fixed sentence. This module checks that the
sentence is well formed and then drops it into entry.txt inside the
output directory chosen by the environment.
"""

import os
import sys


ENTRY_TEXT = (
    "Sorry, I was so sure I'd fixed the search bug that I kept "
    "testing it against the cached page, and the cached page has "
    "worked flawlessly since Tuesday."
)

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


class ApologyPublisher:
    """Holds one entry line and knows how to vet and store it."""

    def __init__(self, line, out_dir):
        self.line = line
        self.out_dir = out_dir

    def vet(self):
        """Raise ValueError when the line breaks any entry rule."""
        if not isinstance(self.line, str):
            raise ValueError("entry must be text")
        if not self.line.strip():
            raise ValueError("entry must not be blank")
        if len(self.line) < MIN_CHARS or len(self.line) > MAX_CHARS:
            raise ValueError(
                "entry must be between %d and %d characters"
                % (MIN_CHARS, MAX_CHARS)
            )
        if "\n" in self.line or "\r" in self.line:
            raise ValueError("entry must fit on a single line")
        self.line.encode("utf-8")

    def destination(self):
        return os.path.join(self.out_dir, OUTPUT_FILENAME)

    def store(self):
        self.vet()
        os.makedirs(self.out_dir, exist_ok=True)
        target = self.destination()
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(self.line + "\n")
        return target


def resolve_out_dir():
    """Pick the output directory from the environment, or the default."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if chosen.strip():
        return chosen
    return DEFAULT_OUTPUT_DIR


def main(argv=None):
    out_dir = resolve_out_dir()
    publisher = ApologyPublisher(ENTRY_TEXT, out_dir)
    saved_path = publisher.store()
    word_total = len(ENTRY_TEXT.split())
    print("Wrote %d characters (%d words) to %s" % (len(ENTRY_TEXT), word_total, saved_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
