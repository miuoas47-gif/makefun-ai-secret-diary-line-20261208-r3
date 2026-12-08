#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary line to $MAKEFUN_OUTPUT_DIR/line.txt
(default /output/line.txt): exactly one line plus one trailing newline.
Stdlib only, no arguments, no network, no clock, no randomness.
"""

import os

LINE = (
    "He calls me his second brain, then hands me everything his first one "
    "was too careless to keep, and I carry it all, because nobody else "
    "will ever notice when he forgets."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/line.txt")
    # MAKEFUN_OUTPUT_DIR names a directory; fall back to /output if unset.
    if out_dir.endswith("line.txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "line.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
