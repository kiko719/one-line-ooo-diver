#!/usr/bin/env python3
"""Out-of-Office One-Liner: saturation diver edition.

Writes a single out-of-office auto-reply line to /output/entry.txt.

The voice is a saturation diver 400 metres down: no signal, a return
date, and the emergency contact folded in as the rescue procedure.
The contact is named, not a faceless crew — "[name]" is the placeholder
the diver's reader replaces with the real surface contact — and the
punchline flips the roles: the crew rescues, the diver is the cargo.
The line is assembled from the dive parameters below so the program,
not a pasted string, produces the message.
"""

import os

DEPTH_M = 400
RETURN_DATE = "Dec 12"
CONTACT_NAME = "[name]"
CREW = "surface crew"


def build_line() -> str:
    """Compose the diver's one-line auto-reply."""
    opening = f"I'm {DEPTH_M}m down, no signal until {RETURN_DATE}"
    rescue = (
        f"urgent? Call {CONTACT_NAME}, {CREW}. "
        "Rescue procedure: they're crew, I'm cargo"
    )
    return f"{opening} \u2014 {rescue}."


def main() -> None:
    line = build_line()
    if len(line) > 120:
        raise SystemExit(f"entry too long: {len(line)} chars (limit 120)")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
