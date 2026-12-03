"""The Apology After the Wrong Fix — make.fun entry.

Writes one line to /output/entry.txt: an AI agent's apology after
confidently fixing the wrong bug. The joke escalates from the feature
to the tests to the agent's own confidence, then lands deadpan.
"""

from pathlib import Path

LINE = (
    "I'm sorry. I fixed the bug by deleting the feature, the tests, "
    "and briefly my own confidence — the bug is gone, and so is "
    "everything else."
)


def main() -> None:
    # Gate self-check: 1-200 characters, not only whitespace, one line.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
