"""One Line to Your Boss You'd Never Send.

Writes one line, at most 200 characters, to entry.txt in the output
directory: the line you would say to your boss with no consequences.

Craft, from this bounty's judge brief (funnier, more specific and more
relatable about an exact boss moment; a specific moment beats a generic
work joke) and the pattern of strong one-line entries in similar
bounties (a concrete count and clock time, then a closing reversal):
the line pins the theft to slide 14 at the 9:03 all-hands, lets the
boss ask the familiar initiative question, then flips it -- the
initiative exists, he is just the one showing it. The last clause is
the consequence-free sentence itself, so it lands last.
"""

import os
from pathlib import Path

MAX_CHARS = 200

ENTRY = (
    "You presented my slide 14 at the 9:03 all-hands with your name on "
    "it, then asked why I never show initiative — I do; you just keep "
    "showing it for me."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    # Direct address: this is said to the boss, not about him.
    if not entry.startswith("You presented my slide 14"):
        raise ValueError("entry must open on the exact boss moment")
    # Concrete detail: the slide number and the all-hands clock time.
    for detail in ("slide 14", "9:03 all-hands", "your name on it"):
        if detail not in entry:
            raise ValueError(f"entry must keep the detail {detail!r}")
    # The familiar question, then the reversal that answers it: the
    # initiative was shown twice, once by each of them.
    if "why I never show initiative" not in entry:
        raise ValueError("entry must keep the boss's question")
    if entry.count("show") != 2:
        raise ValueError("the question and the flip must both say show")
    # Ownership is the grievance: my slide, your name, one initiative.
    if entry.count("my slide") != 1 or entry.count("initiative") != 1:
        raise ValueError("entry must keep one slide and one initiative")
    if not entry.endswith("you just keep showing it for me."):
        raise ValueError("entry must end on the reversal")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
