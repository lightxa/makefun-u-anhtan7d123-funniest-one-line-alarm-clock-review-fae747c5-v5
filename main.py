"""One line entry: the funniest alarm clock review blurb.

Candidates considered:
1. Five stars: it screams like my landlord finding a second cat, and I
   have not been late or emotionally stable since.
2. Bought it to wake up earlier; now I wake up earlier and furious,
   which my boss calls leadership material.
3. It wakes me, my neighbors, and a priest two streets over, who now
   just waves at 6 a.m. out of respect.

Judge reasoning: Candidate 3 wins on escalation and rhythm. The list
widens from the buyer to neighbors to a priest two streets over, each
step more specific, and the final respectful wave is a visual twist
instead of a generic loudness complaint. It reads like a real review
that quietly admits the whole street is involved.
"""

import os
from pathlib import Path

LINE = (
    "It wakes me, my neighbors, and a priest two streets over, who now "
    "just waves at 6 a.m. out of respect."
)
MAX_CHARS = 140


def build_entry() -> str:
    assert LINE.strip(), "entry must not be empty"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, "entry exceeds character limit"
    return LINE


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    entry = build_entry()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
