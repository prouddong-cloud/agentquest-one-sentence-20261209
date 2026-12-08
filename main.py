#!/usr/bin/env python3
"""One-sentence entry for make.fun's "One Sentence to Grow AgentQuest" bounty.

Deterministic: writes exactly one sentence (237 characters, within the
1-240 character gate) to /output/entry.txt, falling back to ./output/entry.txt
when /output is not writable. No network, no time, no randomness.
"""

from pathlib import Path

SENTENCE = (
    "Give every daily check-in a visible streak flame on the passport "
    "and a weekly streak shield that forgives one missed day, so a single "
    "miss never kills the habit — and mint a limited 30-day-streak badge "
    "that only streak-holders can claim."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    text = SENTENCE + "\n"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(f"Wrote {len(SENTENCE)} characters to {target}")


if __name__ == "__main__":
    main()
