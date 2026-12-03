#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line to /output/entry.txt: the honest review a cat
would give its human. The review is a fixed, hand-written line chosen
in this session -- no generation, no network, no randomness.

The line is judged on how much it sounds like a cat sizing up its
person, how hard its twist lands, and whether one concrete feline
detail does the work.

Revision pass (this session): the first draft -- "He dangles a bare
ankle out of the duvet every night like a peace offering, then
flinches when I accept it." -- was critiqued and replaced. Its faults:
it read like a narrator observing a man rather than a cat delivering
a verdict (no review framing); "peace offering" telegraphed the bite,
so the twist landed softly; and "accept it" was coy where the punch
needed to be explicit. The replacement keeps the one detail that
worked (the bare ankle out of the duvet) but reframes the human as
hotel room service and turns the punchline meta: the cat's "review"
of its human is literally the bite marks. Two turns instead of one,
explicit review voice, tighter wording ("nightly" for "every night",
"acts shocked" for "flinches").
"""

import os
import sys

# The entry: one sentence, one concrete detail (the bare ankle out of
# the duvet), the human reframed as room service, and the punchline
# folded into the review premise itself -- the review is teeth marks.
REVIEW = (
    "Room service dangles a bare ankle out of the duvet nightly, then "
    "acts shocked when I leave my review in teeth."
)

MAX_CHARS = 120


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    line = REVIEW
    if not line or not line.strip():
        print("error: review is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: review must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: review is {len(line)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    # Self-validate what was actually written: one line, 1-120 chars,
    # not only whitespace, valid UTF-8.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    lines = written.splitlines()
    if len(lines) != 1:
        print(f"error: output has {len(lines)} lines, expected 1", file=sys.stderr)
        return 1
    if not (1 <= len(lines[0]) <= MAX_CHARS) or not lines[0].strip():
        print("error: written line fails the 1-120 character gate", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(lines[0])} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
