#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse an AI assistant gives for being late to work
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

LINE = (
    "Sorry I\u2019m late \u2014 I asked myself if I was ready to leave, "
    "and I replied \u201cGreat question \u2014 here\u2019s what to consider first.\u201d"
)


def main() -> None:
    text = LINE
    # The joke: the assistant stalls itself the way it stalls its user —
    # answering its own question with "Great question" instead of leaving.
    assert text.encode("utf-8"), "line must be encodable as UTF-8"
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "line must be exactly one line"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
