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


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
