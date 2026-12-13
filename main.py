"""Bathroom-mirror note entry.

Candidates considered (rubric: specific scene + one twist + plausible
mirror-note voice + funny on first read + not a cliche):
1. Morning, lumberjack: you snored like a tiny chainsaw, so coffee's
   hot -- meeting's at nine; you've got this, chainsaw and all.
   (winner: instant visual gag, affectionate nickname, real morning
   logistics, warm callback ending, readable at a glance)
2. Morning, love -- I rescued your good socks from the dryer gremlin;
   they're in my drawer, rent is one hug. (cute, slightly busier)
3. Morning! I fed the cat, watered your plant, and left you the last
   pancake -- yes, I love you that much. (warm but predictable list)
4. Your toothbrush missed you last night. It's forgiving. I'm taking
   notes. (dry and funny, but a nagging edge, less warm)
5. Toothpaste on your chin again, superstar -- consider it wiped;
   now go get that promotion. (specific, milder twist)

Revisions: v1 "I made coffee / go be brilliant" -> "coffee's hot"
plus a length guard -> callback ending "chainsaw and all" instead
of the generic send-off.
"""

import os

NOTE = (
    "Morning, lumberjack: you snored like a tiny chainsaw, "
    "so coffee's hot \u2014 meeting's at nine; you've got this, "
    "chainsaw and all."
)

assert 1 <= len(NOTE) <= 140, "gate: entry.txt must be 1-140 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
