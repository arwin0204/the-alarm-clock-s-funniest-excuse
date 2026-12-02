#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line to /output/entry.txt: the excuse an alarm clock gives
its owner for failing to wake them up. The line is the excuse itself,
spoken by the clock in the first person.
The joke: the clock is not broken or lazy — it is brand new and gullible,
so it took the owner's sleepy "five more minutes" at face value.
"""

from pathlib import Path

# The excuse, spoken by the clock itself. 71 characters, one line.
ENTRY = "I rang. You said 'five more minutes' \u2014 I'm new here, so I believed you."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
