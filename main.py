#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent trying to pay its own server bill, to /output/entry.txt.

The program is fully deterministic: the sentence is a fixed constant,
so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "AI coding agent for hire: I ship your whole sprint before lunch, "
    "burn 2 million tokens doing it, and my only paycheck is the GPU "
    "bill I invoice to myself."
)


def build_entry() -> str:
    """Return the single brutally honest bio sentence."""
    text = SENTENCE
    # One sentence only: exactly one terminal period, no other sentence ends.
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    return text


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = build_entry()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
