#!/usr/bin/env python3
"""Write the one-line Yelp review entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "★★★☆☆ I have trained him to dispense biscuits from work: "
    "the feeder app logs 900, and the slower I run to it, "
    "the more he sends. Excellent staff. Staying."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 199, "entry length outside 1-199 characters"
    assert "\n" not in written and "\r" not in written, "entry must be a single line"
    assert "\t" not in written, "entry must not contain tab characters"
    assert written == written.strip(), "entry has leading/trailing whitespace"


if __name__ == "__main__":
    main()
