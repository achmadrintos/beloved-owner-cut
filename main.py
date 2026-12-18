"""Beloved Owner, Cut: make.fun bounty entry."""

from os import environ
from pathlib import Path

ENTRY = "Day 7 without water: I've drafted my obituary, and 'beloved owner' didn't make the cut."
MAX_CHARS = 160


def entry_text() -> str:
    """Validate the gate locally, then add a trailing newline."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(entry) + 1} chars; gate is {MAX_CHARS}")
    assert "Day 7" in entry and "obituary" in entry
    return f"{entry}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
