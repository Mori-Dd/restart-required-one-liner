"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Writes one line (180 characters) to /output/entry.txt for the
program/v1 harness.

The line is the brutally honest version of the update popup: it
arrives with 40 unsaved tabs open and a deadline minutes away, and
both buttons mean the same thing — the punchline lands on the
final words.
"""

import os

LINE = (
    "Restart required to install updates. You have 40 unsaved tabs "
    "and a deadline in nine minutes, so here are your options: "
    "'Restart now' and 'Restart now, but we're calling it later.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
