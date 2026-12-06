#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single sharp, bold sentence predicting Bitcoin in 2027
to /output/entry.txt (the harness's artifact path).

Pure stdlib, deterministic: the same line on every run.
"""

import os

LINE = (
    "In 2027, Bitcoin crosses $250,000, and the gold bugs who spent a "
    "decade calling it a bubble start quietly buying it in their IRAs."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert line.count(".") == 1, "entry must be a single sentence"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
