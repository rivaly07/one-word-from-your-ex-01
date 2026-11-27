#!/usr/bin/env python3
"""Write exactly one word to the judge's entry file.

An ex says "you had so much potential" as a farewell, so the word is praise worn as a verdict.
"""

import os
import sys

WORD = "Potential"
MAX_BYTES = 24


def build_entry(word):
    """Normalize and validate the word. Returns the payload as str or raises."""
    text = (word or "").strip()
    if not text:
        raise ValueError("entry is empty after stripping whitespace")
    try:
        payload = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not UTF-8 encodable: %s" % exc)
    if len(payload) > MAX_BYTES:
        raise ValueError("entry is %d bytes, max is %d" % (len(payload), MAX_BYTES))
    return text


def main():
    try:
        text = build_entry(WORD)
    except ValueError as exc:
        print("entry rejected: %s" % exc, file=sys.stderr)
        return 1

    payload = text.encode("utf-8")
    if len(payload) > MAX_BYTES:
        print("entry rejected: payload grew past the limit", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(payload)
    print("wrote %d bytes to %s" % (len(payload), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
