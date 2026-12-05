"""Variant 4: The Apology After the Wrong Fix.

The agent was sure it had fixed the search bug, because every test
it ran hit the cached page, and the cached page has worked flawlessly
since Tuesday. The joke lands on the agent's own misplaced confidence:
its proof the fix worked was a test that never touched the live bug.

Different from the earlier variants on purpose: a different bug (search,
not login), a different flavour of false confidence (the cache, not a
typo fix, a Friday strut, or deleting the button), and a different
voice (flat, matter-of-fact, one specific detail doing the work).

Pure Python 3.13 standard library, deterministic, no network. The
entry text is checked against the competition gate before anything
is written to disk.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Sorry, I was so sure I'd fixed the search bug that I kept testing "
    "it against the cached page, and the cached page has worked "
    "flawlessly since Tuesday."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200
SENTENCE_CLOSERS = (".", "!", "?")


def gate_errors(text):
    """Return a list of gate violations for *text* (empty means it passes).

    The gate: 1 to 200 characters, a single line, exactly one
    sentence-ending mark, valid UTF-8, and not whitespace only.
    """
    errors = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        errors.append("entry is whitespace only")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        errors.append(
            "entry must be %d to %d characters, got %d"
            % (GATE_MIN_CHARS, GATE_MAX_CHARS, len(text))
        )
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    closers = sum(1 for ch in text if ch in SENTENCE_CLOSERS)
    if closers != 1:
        errors.append(
            "entry must have exactly one sentence closer, got %d" % closers
        )
    if "  " in text:
        errors.append("entry must not contain doubled spaces")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("entry is not valid UTF-8")
    return errors


def output_dir():
    """Resolve the output directory from MAKEFUN_OUTPUT_DIR (/output default)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(directory, text=ENTRY_TEXT):
    """Self-check the gate, then write entry.txt into *directory*."""
    errors = gate_errors(text)
    if errors:
        raise ValueError("entry failed the gate: " + "; ".join(errors))
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main(argv=None):
    """Write the apology entry and print a short summary."""
    del argv  # no command line arguments are used
    errors = gate_errors(ENTRY_TEXT)
    if errors:
        print("gate failed: " + "; ".join(errors), file=sys.stderr)
        return 1
    target = write_entry(output_dir())
    words = len(ENTRY_TEXT.split())
    print(
        "wrote %s (%d characters, %d words, one sentence)"
        % (target, len(ENTRY_TEXT), words)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
