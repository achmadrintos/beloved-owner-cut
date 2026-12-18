"""Beloved Owner, Cut: a houseplant's one-line complaint text.

The judge brief rewards the bigger laugh first, then the plant's
own voice, a joke grown out of the week of neglect, and tight
phrasing readable in one breath. Wounded dignity does the work:
the plant has drafted its obituary and edited the owner out of it.
"""

from os import environ
from pathlib import Path

# Revised after a local run: the obituary edit stays the punchline.
# One short text message, exactly as it would arrive on a phone.
# The week without water is named in the first three words.
ENTRY = (
    "Day 7 without water: I've drafted my obituary, "
    "and 'beloved owner' didn't make the cut."
)
MAX_CHARS = 160


def entry_text() -> str:
    """Validate the gate and the brief locally, then add a newline."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(entry) + 1} chars; gate is {MAX_CHARS}")
    # The neglect, the plant voice and the punchline must all land.
    assert "Day 7" in entry and "obituary" in entry
    assert "\n" not in entry
    return f"{entry}\n"


def emit() -> Path:
    """Write entry.txt into the harness output folder."""
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
