#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest (make.fun).

Writes a single funny one-line excuse for being late to
/output/entry.txt (or $OUT_DIR/entry.txt when set, for local testing).

The line: first-person, one concrete morning detail (the alarm), and the
punchline in the second half -- the phone "mishearing" AM as PM, plus a
deadpan shrug that sells it as something you could actually say out loud.
"""

import os

# The winning line, chosen by mock-judging 12 candidates against the
# judge brief (surprise first, then relatability, then crispness):
#  - "My alarm went off, I snoozed it, and my phone died protecting my
#    sleep schedule." -- sweet, but the punchline is predictable.
#  - "I set five alarms and my phone, clearly unionised, went on strike
#    at the same time." -- fun image, weaker ending.
#  - "My cat sat on my laptop, my keys, and finally my shoes, in that
#    order, like she had a plan." -- specific and visual, but the joke
#    lands soft and the cat trope is well-worn.
#  - "I woke up on time, but my bed filed a counter-offer I couldn't
#    refuse." -- relatable, but the bed-won't-let-go gag is a cliche.
#  - "I set my alarm for 6 AM, my phone heard 6 PM, and honestly I
#    respect the optimism." -- WINNER: a fresh AM/PM twist nobody has
#    heard a hundred times, instantly relatable (alarms + phones),
#    crisp at 82 characters, and the deadpan last clause is the kind of
#    thing you can actually say out loud to a boss.
EXCUSE = "I set my alarm for 6 AM, my phone heard 6 PM, and honestly I respect the optimism."

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the gate the sealed scorer checks: 1-160 UTF-8 chars,
    a single line, not only whitespace."""
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in line.rstrip("\n"):
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, over the {MAX_CHARS} limit")


def main() -> None:
    validate(EXCUSE)
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
