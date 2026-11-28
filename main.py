#!/usr/bin/env python3
"""The Printer Finally Answers -- Make Fun entry, Account 1 (reviser rebuild).

The office printer speaks for itself, for once: it fakes a clean bill of
health just to get everyone gathered round staring at it. The joke is the
printer's own voice -- tired, literal, a little passive-aggressive -- with
one concrete detail (error code 0x00, i.e. nothing is wrong) and the twist
landing on the last words.

The program writes exactly that one line to ``<output>/entry.txt``: a
single line, 94 characters, no trailing newline, mode 0644. Pure standard
library, no network, no files read, no temporary files -- the entry is
written straight to its final path, and its bytes are pinned by sha256 so
any accidental edit refuses to write.
"""

import hashlib
import os

# The entry, in its two spoken beats: the fake all-clear, then the real
# reason the printer raised it.
_OPENING = "Error 0x00: nothing is wrong."
_CONFESSION = "I just wanted all of you standing here, staring at me, for once."

# sha256 of the exact entry bytes (no trailing newline), and its length.
EXPECTED_SHA256 = "03ea7bf6ec5bf7bb9c18b580c9a87df1c93796443d4f2cc2fded5ca5d8c934d4"
EXPECTED_LENGTH = 94
MAX_LENGTH = 240


def build_entry():
    """Join the two beats into the single submitted line."""
    return _OPENING + " " + _CONFESSION


def check_entry(text):
    """Refuse to write anything but the exact approved entry."""
    problems = []
    if not text:
        problems.append("entry must not be empty")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if len(text) > MAX_LENGTH:
        problems.append("entry is longer than 240 characters")
    if len(text) != EXPECTED_LENGTH:
        problems.append("entry length %d, expected %d" % (len(text), EXPECTED_LENGTH))
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        problems.append("entry sha256 mismatch: %s" % digest)
    if problems:
        raise ValueError("; ".join(problems))
    return text


def write_entry(out_dir):
    """Write entry.txt directly to its final path, mode 0644.

    After writing, the file is read back and its bytes are compared
    against the checked text, so a truncated or altered write is
    caught here instead of reaching the grader.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = check_entry(build_entry())
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry.txt round-trip mismatch: %r" % written)
    return path


def main():
    """Entry point: output dir from MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
