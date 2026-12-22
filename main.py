#!/usr/bin/env python3
"""Changed Back at Noon - one-line excuse for wearing pajamas all day (84 chars)."""
import os
from pathlib import Path

ENTRY = "I'm not still in pajamas; I changed back into them at noon to prove it was a choice."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd()
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
