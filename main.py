#!/usr/bin/env python3
"""Name the Robot Band - make.fun entry.

Writes one funny name for a band made of robots, plus a few words on
its hit song, to /output/entry.txt - all under 200 characters.

The angle: no beep-boop, no 404, no Roomba, no "does not compute".
The joke is an inversion - the band is the very test that decides
who is human, and the robots fail it themselves. The name lands on
the first read; the hit song's parenthetical is the second laugh,
and it fits the band's name exactly: a captcha band that cannot
prove it is human. Short, repeatable, no explaining of the joke.
"""

import os

ENTRY = (
    "The Captchas \u2014 hit single 'Prove You're Human (We Can't)'."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    # Self-check against the competition gate: UTF-8 text, 1-200 chars,
    # not only whitespace, a single line.
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} characters, must be 1-200")
    if text != text.strip() or "\n" in text:
        raise SystemExit("entry must be one clean line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
