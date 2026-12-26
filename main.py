"""Funniest one-line world prediction for 2030.

The eerie part is how close it already is: agents attending meetings
for their owners is shipping now. The joke lands when the two AIs,
briefing each other afterwards, reach the verdict every human in
the meeting was already thinking.
"""

import os
from pathlib import Path

ENTRY = (
    "By 2030, my AI will attend your meeting, brief your AI "
    "afterward, and both will quietly agree the whole thing "
    "could have been an email."
)
LIMIT = 180


def render() -> str:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    assert "2030" in ENTRY
    return ENTRY


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
