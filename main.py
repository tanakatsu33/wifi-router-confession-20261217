#!/usr/bin/env python3
"""make.fun entry: One Line: Your Wi-Fi Router Finally Confesses.

Validates the one-line confession and writes it to entry.txt in the
output directory ($MAKEFUN_OUTPUT_DIR, or /output if unset), encoded
as UTF-8 with no trailing newline.
"""

import os
import re
import sys
from pathlib import Path

LINE = (
    "Every night at 11:47 I fake my own death for exactly nine minutes, "
    "because it's the only time you look up from me and remember you have a family."
)
MAX_CHARS = 280


def check(text: str) -> None:
    """Raise ValueError unless text is a valid single-line, single-sentence entry."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars; limit is {MAX_CHARS}")
    if not text.startswith("Every night at 11:47 I fake my own death"):
        raise ValueError("entry must begin with the required opening phrase")
    if not text.endswith("remember you have a family."):
        raise ValueError("entry must end with the required closing phrase")
    # Exactly one sentence: the only terminal mark (. ! ?) followed by
    # whitespace or end-of-text must be the final one. The colon in "11:47"
    # and the apostrophe in "it's" don't count as sentence breaks.
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    if len(re.findall(r"[.!?]+(?=\s|$)", text)) != 1:
        raise ValueError("entry must be a single sentence")


def main() -> int:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    # write_bytes, not write_text: no newline translation, no trailing newline.
    out_file.write_bytes(LINE.encode("utf-8"))
    print(f"wrote {len(LINE)} chars to {out_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
