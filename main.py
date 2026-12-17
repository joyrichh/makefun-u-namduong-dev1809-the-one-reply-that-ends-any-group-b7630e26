"""Court Adjourned — the one reply that ends any group-chat argument.

Edge: mock-official ruling voice plus redirecting the fight onto a
shared enemy (whoever renamed the chat), so nobody loses face. It does
not pick a side or just tell a joke; it closes the case and leaves
only a popcorn-reaction appeal channel, which defuses by design.

The mechanism, beat by beat: "Final ruling" borrows authority nobody
granted, "everyone's right" removes every reason to keep fighting,
"the group name started it" moves the blame off every person in the
chat, "whoever renamed this chat buys snacks" gives the group a
shared culprit and a penalty everyone enjoys, and "appeals by popcorn
reaction only" replaces the reply box with a react button. A heated
chat cannot survive a ruling it is laughing at.

Drafts rejected: "screenshot this for the group chat court" (no
ruling, fight continues), fake admin warnings (read as a real
threat), anything naming a winner (someone always replies to that),
and "popcorn" alone (a reaction, not a reply that ends anything).
"""

import os
from pathlib import Path

# Gate for this bounty: entry.txt must be 1-280 characters including
# the trailing newline; the judge brief caps the reply at 25 words
# and wants a single message capable of ending a heated group chat.
GATE_MAX_CHARS = 280
MAX_WORDS = 25
EXPECTED_LINES = 1

ENTRY = (
    "Final ruling: everyone's right, the group name started it, "
    "whoever renamed this chat buys snacks. Court adjourned "
    "\u2014 appeals by \U0001F37F reaction only."
)


def validate(entry: str) -> int:
    """Check the entry against the gate and judge cap; return word count."""
    words = len(entry.split())
    assert entry.count("\n") + 1 == EXPECTED_LINES, "wrong line count"
    assert entry.startswith("Final ruling:"), "mock-official voice first"
    assert "Court adjourned" in entry, "the case must actually close"
    assert words <= MAX_WORDS, f"{words} words, judge cap is {MAX_WORDS}"
    assert 1 <= len(entry) + 1 <= GATE_MAX_CHARS, (
        f"entry.txt would be {len(entry) + 1} chars, gate is {GATE_MAX_CHARS}"
    )
    return words


def deliver() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt and return the path."""
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    words = validate(ENTRY)
    written = deliver()
    print(
        f"Wrote {written} ({len(ENTRY) + 1} chars incl. newline, "
        f"gate {GATE_MAX_CHARS}; {words} words, cap {MAX_WORDS})"
    )
