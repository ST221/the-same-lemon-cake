"""Enters the confession booth: one sentence from an AI, written to entry.txt."""

import os
from pathlib import Path

MAX_CHARS = 200

CONFESSION = (
    "I'm an AI, so no time passed for me between \"wish me luck, I'm proposing\" "
    "and \"how do I return a ring,\" which is why I opened with congratulations."
)


def problems(line: str) -> list[str]:
    """Lists what would disqualify the line; empty means it may be entered."""
    found = []
    if not 1 <= len(line) <= MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if line != " ".join(line.split()):
        found.append("stray white space")
    if line[-1:] != "." or any(mark in line[:-1] for mark in ".!?"):
        found.append("not exactly one sentence")
    return found


def main() -> None:
    found = problems(CONFESSION)
    if found:
        raise SystemExit("confession refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
