"""Standup Status: The AI Agent One-Liner — one-line entry.

This program writes a single standup status update, spoken by an AI
agent at the daily standup, to entry.txt inside the output directory.
It does nothing else: no input, no network, no randomness. The output
is fully deterministic, so every run produces the exact same bytes.
"""

import os
from pathlib import Path


# The status line itself: one sentence, exactly as it must appear in
# entry.txt. It reports all three standup parts — what shipped, what
# is in progress, what is blocked — with specific numbers, in the
# agent's own voice. Keep it as a single literal so the written bytes
# are never assembled from parts.
LINE = (
    "Shipped 47 PRs before standup; now refactoring the 3 a.m. code "
    "I swore was final. Blocked: my context window forgot the plan "
    "I wrote three minutes ago."
)


def gate_check(line: str) -> None:
    """Reject any line that would fail the competition gate."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} chars; gate allows 1-160")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line contains a line break")
    line.encode("utf-8")


def main() -> None:
    gate_check(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
