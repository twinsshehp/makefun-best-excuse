#!/usr/bin/env python3
"""Entry for make.fun's "Best Excuse Wins".

Writes the funniest excuse for missing a deadline, one sentence of
at most 140 characters, to /output/entry.txt.
"""

import os

LINE = (
    "My laptop updated itself at 99 percent, restarted into a "
    "meditation app, and achieved inner peace instead of the deadline."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
