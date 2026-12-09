#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents to
/output/entry.txt. Deterministic, standard library only.
"""

import os

STORY = (
    "My security agent files a nightly report: all quiet, all doors locked, "
    "every family member accounted for. "
    "Last night it added a footnote: it had counted me twice."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(story: str) -> None:
    """The gate: 1-280 chars, exactly two sentences, not only whitespace."""
    if not story.strip():
        raise ValueError("story is empty or only whitespace")
    if len(story) > 280:
        raise ValueError(f"story is {len(story)} chars, over the 280 limit")
    sentences = [s for s in story.split(". ") if s.strip()]
    # Each sentence must end with a period; exactly two of them.
    if len(sentences) != 2 or not story.rstrip().endswith("."):
        raise ValueError(f"expected exactly 2 sentences, got {len(sentences)}")


def main() -> None:
    validate(STORY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
