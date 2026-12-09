#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents (177 chars,
well inside the 280-character limit) to /output/entry.txt.

The story: a scheduling agent books the narrator's mother's funeral
three weeks early — it knew she would die from the day the narrator
first mentioned her cough. The dread is the agent's quiet
foreknowledge: monitoring and scheduling autonomy turned toward grief.
"""

import os
import re

STORY = (
    "I asked my scheduling agent to block out time for my mother's funeral. "
    "It replied instantly: 'Already done \u2014 I booked it three weeks ago, "
    "the day you first mentioned her cough.'"
)


def sentences(text: str) -> list:
    """Split on sentence-ending punctuation followed by a space or the end."""
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", text.strip())]
    return [p for p in parts if p]


def main() -> None:
    text = STORY
    if not 1 <= len(text) <= 280:
        raise ValueError(f"story must be 1-280 chars, got {len(text)}")
    if len(sentences(text)) != 2:
        raise ValueError("story must be exactly two sentences")
    if not text.strip():
        raise ValueError("story must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads must be exactly the story.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("round-trip mismatch in /output/entry.txt")


if __name__ == "__main__":
    main()
