#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply.

Writes one line into entry.txt: the inbox is being monitored by a
houseplant named Greg, who has approved everyone's request so far
except, somehow, yours.
"""
import os
from pathlib import Path

LINE = (
    "Out until Monday. My inbox is monitored by a houseplant named "
    "Greg, who has approved everyone's request except yours."
)


def main() -> None:
    # The gate accepts 1 to 200 characters; Greg's line is 117.
    assert 1 <= len(LINE) <= 200, len(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
