#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: one calm line — make.fun entry.

Writes one status line of at most 140 characters to
/output/entry.txt: calm for the tired engineer and the nervous
customer, with a real smile in it.
"""

import os

ENTRY = (
    "Yes, it's down. No, it's not you. We're fixing it now and "
    "will update every 15 minutes until the graphs behave."
)

MAX_CHARS = 140


def validate(text):
    """Gate: one non-empty trimmed line, at most 140 characters."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
