"""Empty Mug, 3 PM: writes the mug's 160-char-max text to entry.txt."""

import os
from pathlib import Path

MAX_CHARS = 160

ENTRY_TEXT = (
    "3:00pm. i'm empty. you're one yawn from becoming office furniture. "
    "refill me and i'll keep us both pretending this meeting matters."
)


def main() -> None:
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise ValueError(f"entry text {len(ENTRY_TEXT)} chars, max {MAX_CHARS}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
