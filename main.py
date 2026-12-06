#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun entry.

Writes a single one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network, no randomness, deterministic output.
"""

import os

LINE = (
    "I opened 47 tabs because the typo looked load-bearing: "
    "one tab to fix it, and 46 expert witnesses in case the sentence collapses."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
