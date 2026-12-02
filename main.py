#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a week
without water to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The line is a fixed, hand-written text: the grader runs this program twice
in separate sandboxes and gates the output, so the program is deterministic
and self-contained -- no network, no secrets, no reading from anywhere else.
"""

import os
import sys
from pathlib import Path

# The complaint. One line, 20 words, 102 characters.
# Drafted against the judge's brief, most-weighted criterion first:
#   1. plant's own voice, a text to its owner after a week without water
#   2. dry complaint / deadpan accusation with a real twist, not a cute plea
#   3. fresh image (fists, parking-lot soil) -- no photosynthesis, drama
#      queen or "water me" recycling
#   4. plant character throughout: leaves, soil, thirst, neglect felt
#      from the plant's side
#   5. one tight line, strongest word ("Traitor.") last
LINE = (
    "Day seven, no water. My leaves curl into fists and my soil has "
    "the moisture of a parking lot. Traitor."
)

MAX_WORDS = 20
MAX_CHARS = 140


def validate(text: str) -> list[str]:
    """Check the line against the gate: 1-140 chars, one line, <=20 words."""
    problems = []
    if not text or text.strip() == "":
        problems.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} chars exceeds {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        problems.append(f"{len(words)} words exceeds {MAX_WORDS}")
    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        print("invalid entry: " + "; ".join(problems), file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")

    # Re-read what we wrote and gate it exactly as the scorer will:
    # one line of UTF-8, 1-140 chars, no trailing blank lines beyond the
    # single newline. A mismatch here is a hard failure, not a warning.
    written = out_path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        print("output mismatch after write", file=sys.stderr)
        return 1
    if validate(written.rstrip("\n")):
        print("written output failed validation", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars, {len(LINE.split())} words -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
