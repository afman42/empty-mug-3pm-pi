import os
from pathlib import Path

ENTRY_TEXT = (
    "3:00pm. i'm empty. you're one yawn from becoming office furniture. "
    "refill me and i'll keep us both pretending this meeting matters."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
