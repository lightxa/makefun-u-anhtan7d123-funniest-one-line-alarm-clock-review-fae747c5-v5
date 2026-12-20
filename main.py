"""Funniest one line alarm clock review.

Candidates considered:
1. Five stars for waking the whole street, loud but familiar.
2. A snooze button with trust issues, neat but abstract.
3. An alarm so loud a priest two streets over now waves at 6 a.m.
   out of respect.

Judge reasoning: the third review proves the volume with a witness,
then lands a warm little ritual as the twist. Specific, visual,
and over before it can wear out.
"""

import os
from pathlib import Path


LINE = (
    "It wakes me, my neighbors, and a priest two streets over, who "
    "now just waves at 6 a.m. out of respect."
)


def build_entry() -> str:
    """Return the final single line entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text) <= 140
    assert "priest" in text
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
