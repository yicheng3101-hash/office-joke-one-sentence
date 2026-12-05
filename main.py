#!/usr/bin/env python3
"""Write one original office-life joke to /output/entry.txt.

The bounty asks for exactly one sentence, under 200 characters, about
office life, judged head to head on humour first, then originality,
then clarity. The joke is a single fixed string, written here by hand,
so the program is deterministic: every run writes the same bytes,
with no network access, no randomness and no third-party packages.

The joke was rebuilt after studying the field. No scores are published
yet for this bounty (blind rounds, first round judged 2026-12-06), so
the strongest entries were picked by applying the judge's published
brief to a 30-entry sample of the actual submitted lines. The three
strongest, by that brief, were:
  - the vending-machine repairman waved into one meeting in 2021 who
    is now VP of Strategy while the reporter's Twix still dangles in
    B4 (concrete object, surprising promotion, one exact detail);
  - the reorg glitch that listed the reporter as their own manager,
    so they held their own performance review and gave themselves
    "Meets Expectations" (clean setup, surprising turn);
  - the security badge that opens every door except the one to the
    meeting where they decide the reporter's salary (shortest, every
    word pulls toward the punchline).
The combined pattern is a status inversion around one concrete office
object, with a specific detail and a short sharp payoff. This joke
follows it with a fresh object and turn nobody in the sample used:
the out-of-office reply itself gets promoted, attends the meetings
the reporter skips, and the reporter just reads its minutes. It
avoids the field's saturated lines ("per my last email", printer
jams, meetings about meetings).

The file is written with no trailing newline, so the gate counts
exactly the joke's 103 characters.
"""

import os
import sys

JOKE = (
    "My out-of-office reply got promoted, so now it attends "
    "the meetings I skip and I just read its minutes."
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
