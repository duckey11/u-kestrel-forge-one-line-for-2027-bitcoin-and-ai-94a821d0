#!/usr/bin/env python3
"""One line for 2027: Bitcoin and AI.

Writes a single honest, hedged prediction to /output/entry.txt.
"""
import os

LINE = (
    "I bet Pak Budi's AI agent buys 1 bitcoin in 2027, "
    "lends it to a DAO for votes, and ends up legally "
    "hiring Pak Budi to supervise itself."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
