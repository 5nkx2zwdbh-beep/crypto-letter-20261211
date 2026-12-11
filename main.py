#!/usr/bin/env python3
"""You are not the trade: deterministic entry program.

Standard library only, no network. Revised after gate check. Revised after gate check, under 700 chars. Writes the entry text to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = 'Hey. I know that sick, hollow feeling, like the floor moved and everyone else kept standing. You are not stupid; you were new, and the market charges tuition.\nHere is the one lesson worth keeping: never risk money whose loss would change how you sleep, and write your exit down before you enter, while you are still calm.\nTake a week off the charts. Eat, walk, tell one person the truth. Then come back smaller and steadier. I have been exactly where you are, and it gets quieter. You are not the trade.'
MAX_CHARS = 700


def check_entry(text):
    """Gate checks for the crypto letter: trimmed, length cap, single line when capped tight."""
    if not text or text != text.strip():
        raise ValueError("entry must be trimmed")
    if MAX_CHARS and len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    if MAX_CHARS and MAX_CHARS <= 280 and "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    text = check_entry(ENTRY)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"entry saved to {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
