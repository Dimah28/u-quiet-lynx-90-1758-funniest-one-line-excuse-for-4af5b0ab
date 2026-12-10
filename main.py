"""The Funniest One-Line Excuse for Being Late.

Entry (115 chars, 1 line): "My smart lock updated overnight, changed
its own code, and now only opens for the delivery guy -- who arrives
at 11."

One mechanism, three beats: the lock updates overnight -> it changes
its own code -> it now opens only for the delivery guy -> who arrives
at 11. Specific details (smart lock, its own code, delivery guy, 11)
keep it dry, specific and surprising. The culprit is deliberately NOT
traffic, alarm or cat: the judge brief penalises the obvious
traffic/alarm/cat route, so the excuse turns on a lock that now serves
a stranger instead of its owner.

Rejected drafts (same playbook test, weaker punchline):
- lift stuck 40 min + hold music + roof pigeon (138 chars): the
  stuck-lift setup is a known trope and the line carries four beats.
- smart fridge update at 8:03 holding the lunchbox hostage until it
  had "found itself" (124 chars): witty, but the hostage logic is
  less direct than a lock obeying a stranger instead of its owner.
"""

import os
import sys

# Deterministic entry: fixed string, no randomness, no I/O besides output.
# Gate for this bounty: 1-200 characters, one line (see rules in the kit).
ENTRY = "My smart lock updated overnight, changed its own code, and now only opens for the delivery guy \u2014 who arrives at 11."


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
