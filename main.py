#!/usr/bin/env python3
"""One-line joke about a phone dying at 1% battery.

The program writes a single funny line to /output/entry.txt.
The line must be one line, 1-140 characters, not only whitespace.
"""

import os

LINE = (
    "My phone died at 1% mid-text, so my boss's last words from me were "
    "'Sorry I'm runn' \u2014 the most accurate thing I've ever sent."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-140 chars, one line,
    # not only whitespace. Fail loudly instead of shipping an invalid entry.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
