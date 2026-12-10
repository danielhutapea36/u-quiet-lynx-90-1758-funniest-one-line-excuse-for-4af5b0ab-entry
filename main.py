#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt.

The line: a nose-led detour. No traffic jam, no alarm, no cat — the
excuse is a smell so good it hijacked three blocks of walking, and the
speaker only remembers the appointment afterwards. Setup + punchline in
one breath, warm and self-recognising.
"""

import os

LINE = "Sorry I'm late - I followed the smell of fresh bread for three blocks before I remembered I had somewhere to be."

# Generic-template guard: the bounty rejects stock excuses, so refuse
# to ship one if the line ever drifts into the usual tropes.
BANNED_PHRASES = ("traffic was bad", "alarm didn't go off", "my alarm",
                   "stuck in traffic")

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only whitespace, on a single line.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    line = LINE.strip()
    if not (1 <= len(line) <= 120):
        raise ValueError(f"line is {len(line)} characters, gate needs 1-120")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    lowered = line.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            raise ValueError(f"line uses a generic template: {phrase!r}")
    # Keep the line plain ASCII: byte count then equals character count,
    # and the tie-break rewards the smaller text.
    line.encode("ascii")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back and confirm the file holds exactly the line plus newline.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise ValueError("round-trip check failed: entry.txt mismatch")


if __name__ == "__main__":
    main()
