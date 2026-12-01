#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One-Liner Roast: Tech Startup Pitches"
($$2, https://make.fun/bounty/u-hamsyh-one-liner-roast-tech-startup-pitches-2887dd89),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a one-line roast of a tech startup pitch: a real observation about vanity metrics, turning on the specific image of two users becoming eight, lean enough to repeat at a bar.
"""

import os
from pathlib import Path

LINE = (
    'Our growth is 400% month over month — from two users to eight.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
