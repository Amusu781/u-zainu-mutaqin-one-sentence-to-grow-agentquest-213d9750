#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding one concrete growth idea for
AgentQuest to /output/entry.txt: a streak-gated badge mint that ties
the daily check-in loop to the badge mint itself. The output is fully
deterministic: the same sentence is written on every run.
"""

import os

SENTENCE = (
    "Let a 7-day check-in streak open a 24-hour window to mint a limited "
    "streak badge, so the daily check-in becomes the only way to earn a "
    "badge collectors cannot buy later."
)


def main() -> None:
    # The grader mounts /output read-only for its user, so never delete
    # the directory itself: only create it if missing, then write inside.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
