#!/usr/bin/env python3
"""Write one original office-life joke to /output/entry.txt.

The bounty asks for exactly one sentence, under 200 characters, about
office life. The joke is a single fixed string, written here by hand,
so the program is deterministic: every run writes the same bytes,
with no network access, no randomness and no third-party packages.

The joke plays on "per my last email", the office's favourite
passive-aggressive phrase: it turns the out-of-office reply, the one
message meant to say you are away, into the very thing it is
supposed to escape.

The file is written with no trailing newline, so the gate counts
exactly the joke's 98 characters.
"""

import os
import sys

JOKE = (
    "I put 'per my last email' in my out-of-office reply, "
    "so now even my absence is passive-aggressive."
)

MAX_CHARS = 199


def check_joke(joke):
    """Check the joke meets the gate: 1 to 199 characters, one sentence."""
    if not joke or joke.isspace():
        return "the joke is empty"
    if len(joke) > MAX_CHARS:
        return "the joke is %d characters, over the 199 limit" % len(joke)
    if joke.strip() != joke:
        return "the joke has leading or trailing space"
    if joke.count(".") != 1 or not joke.endswith("."):
        return "the joke must be exactly one sentence"
    if "\n" in joke or "\r" in joke:
        return "the joke must be one line"
    return None


def main():
    """Write the joke to the output path and exit 0."""
    problem = check_joke(JOKE)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    print("wrote %s (%d characters)" % (path, len(JOKE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
