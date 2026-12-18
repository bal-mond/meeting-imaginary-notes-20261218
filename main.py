"""Funniest excuse for missing a meeting — one-liner entry.

Writes a single English sentence (18 words) to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output), per the competition gate.
"""

import os
from pathlib import Path

# The entry: 18 words, one sentence, well under the 150-char limit.
LINE = "Sorry, I attended the meeting in my head, took excellent imaginary notes, and forgot reality needed me too."

def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
