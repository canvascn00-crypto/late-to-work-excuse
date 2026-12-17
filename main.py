#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single-line excuse to /output/entry.txt.
Deterministic, standard-library only, no network access.
Gate: UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: the elevator stalled, a stranger pitched his "
    "crypto coin for 20 minutes, and freedom cost me twenty bucks."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
