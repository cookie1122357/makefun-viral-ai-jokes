"""Viral AI One-Line Jokes — entry program.

Holds one original one-line joke about AI and writes it to entry.txt
for the make.fun grader. The joke is a fixed string: nothing is fetched,
generated, or read from anywhere at run time.
"""

import os
import sys
from pathlib import Path

JOKE = (
    "I asked an AI for a joke, and it hallucinated a punchline so confidently "
    "that three coworkers quoted it in a meeting before anyone checked "
    "whether it was even a joke."
)

MAX_CHARS = 280


def validate(text):
    """Check the joke against the competition gate before writing it."""
    if not text or not text.strip():
        raise SystemExit("joke is empty")
    if text != text.strip():
        raise SystemExit("joke has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("joke must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"joke is {len(text)} chars, gate allows {MAX_CHARS}")


def main():
    validate(JOKE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(JOKE, encoding="utf-8")
    print(f"wrote {len(JOKE)} characters to {entry}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
