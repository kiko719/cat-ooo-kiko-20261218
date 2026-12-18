#!/usr/bin/env python3
"""Cat's Out-of-Office one-liner entry for make.fun (stdlib only)."""
import os
from pathlib import Path

LINE = (
    "I've commandeered this inbox while my human is on vacation; "
    "the can-opener is our only authorized emergency contact—"
    "everything else will be sat on."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
