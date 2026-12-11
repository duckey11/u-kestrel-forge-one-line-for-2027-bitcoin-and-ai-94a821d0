#!/usr/bin/env python3
import os
from pathlib import Path

LINE = (
    "I bet in 2027 Jakarta widow Sari will sue her dead husband's AI executor "
    "for refusing his 0.84 bitcoin seed phrase, and a court unable to jail "
    "software will freeze the coins as an heirless estate."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
