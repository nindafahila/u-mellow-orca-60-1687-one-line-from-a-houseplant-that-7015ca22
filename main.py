#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes one line to <output>/entry.txt: a houseplant that stopped
reaching for the light in March, was noticed in November, watered
once and called "a phase" — deadpan, resigned, and quietly accusing
anyone who has ever killed a plant. Inside the gate's 160
characters.

Deterministic, standard library only, no network. Outside the
grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "I stopped reaching for the light in March. You noticed in "
    "November, watered me once, and called it 'a phase.' "
    "It's not a phase. It's a conclusion."
)


MAX_CHARS = 160  # the gate's limit for this bounty


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # /output is the grader's mount (root-owned, mode 0777): write
    # inside it, never chmod it - that raises EPERM as user 65534.
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
