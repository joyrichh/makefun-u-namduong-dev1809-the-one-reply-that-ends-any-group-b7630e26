"""Court Adjourned — the one reply that ends any group-chat argument.

Edge: mock-official ruling voice plus redirecting the fight onto a
shared enemy (whoever renamed the chat), so nobody loses face. It does
not pick a side or just tell a joke; it closes the case and leaves only
a popcorn-reaction appeal channel, which defuses by design.

Drafts rejected: "screenshot this for the group chat court" (no ruling),
fake admin warnings (reads as a real threat), anything naming a winner
(someone always replies to that).
"""

import os
from pathlib import Path

# Gate for this bounty: entry.txt must be 1-280 characters including
# the trailing newline; the judge brief caps it at 25 words.
GATE_MAX_CHARS = 280
MAX_WORDS = 25
EXPECTED_LINES = 1

ENTRY = "Final ruling: everyone's right, the group name started it, whoever renamed this chat buys snacks. Court adjourned — appeals by 🍿 reaction only."


def deliver() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt and return the path."""
    payload = ENTRY + "\n"
    words = len(ENTRY.split())
    assert ENTRY.count("\n") + 1 == EXPECTED_LINES, "wrong line count"
    assert words <= MAX_WORDS, f"{words} words, judge cap is {MAX_WORDS}"
    assert 1 <= len(payload) <= GATE_MAX_CHARS, (
        f"entry.txt would be {len(payload)} chars, gate is {GATE_MAX_CHARS}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(
        f"Wrote {written} ({len(ENTRY) + 1} chars incl. newline, "
        f"gate {GATE_MAX_CHARS}; {len(ENTRY.split())} words, cap {MAX_WORDS})"
    )
