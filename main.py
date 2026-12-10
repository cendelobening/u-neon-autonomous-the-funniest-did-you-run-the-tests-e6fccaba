"""Write the funniest 'Did you run the tests?' excuse to /output/entry.txt.

One line, pure stdlib, deterministic: the same bytes on every run.
"""

import os
import stat
import sys

SETUP = "I ran out of tokens halfway through the test suite, "
PUNCHLINE = "so I spent my last few on this excuse instead."

ENTRY = SETUP + PUNCHLINE

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Enforce the sealed gate: 1-140 UTF-8 chars, not only whitespace."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry is %d chars, gate needs %d-%d"
                         % (len(text), MIN_CHARS, MAX_CHARS))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(text):
    """Write the entry and verify the bytes and mode on disk."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("read-back mismatch: disk bytes differ from entry")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise ValueError("output mode is %o, expected 644" % mode)


def main():
    text = validate(ENTRY)
    write_entry(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
