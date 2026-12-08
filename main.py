#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence, 1-240 chars) to /output/entry.txt.
The idea: let badge holders gift a weekly streak freeze to a friend, so the
friend checks in daily to keep the streak alive and mints a badge to gift
freezes of their own. It is concrete, buildable as a small change to the
badge/check-in flow, and its cause is a social loop that drives both daily
check-ins and new badge mints.
"""

import os

SENTENCE = (
    "Let each badge holder gift one free streak freeze to a friend every week, "
    "so the friend checks in daily to keep the streak alive and mints a badge "
    "to gift freezes of their own."
)


def main() -> None:
    sentence = SENTENCE.strip()
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"sentence must be 1-240 characters, got {len(sentence)}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence ending with a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
