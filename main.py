#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — entry program.

Writes a single brutally honest, slightly unpopular truth to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local tests).
Deterministic: the same bytes on every run.
"""

import os

LINE = "Nobody wants the truth; they want their opinion repeated in better grammar."


def validate(line):
    """Gate mirror: 1-200 chars, one sentence, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} chars, over the 200-char cap")
    if line.count(".") + line.count("!") + line.count("?") != 1:
        raise ValueError("entry must be exactly one sentence")
    return True


def verify_written(path, expected):
    """Read the file back and prove it is byte-identical to the line."""
    with open(path, "rb") as f:
        data = f.read()
    if data != expected.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the line")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    verify_written(path, LINE)
    print(f"wrote {len(LINE.encode('utf-8'))} bytes to {path}")
    print(f"chars: {len(LINE)}  one line: {LINE.count(chr(10)) == 0}")


if __name__ == "__main__":
    main()
