#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

One line, 115 characters: a smart lock that updated overnight, changed
its own code, and now only opens for the delivery guy — who arrives at 11.

Deterministic: the same entry is written on every run.
"""
import os

ENTRY = "My smart lock updated overnight, changed its own code, and now only opens for the delivery guy \u2014 who arrives at 11."


def validate_entry(text):
    """Gate: /output/entry.txt UTF-8, 1-200 characters, one line, not blank."""
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
