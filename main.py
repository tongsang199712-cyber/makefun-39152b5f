"""A smoke detector reviews dinner."""

import os
from pathlib import Path

LINE = (
    "One star: the chef served the chicken so blackened I filed it "
    "under arson and still had to sing the alarm solo."
)


def write_entry() -> Path:
    assert LINE and LINE.strip() == LINE
    assert LINE.count("\n") == 0
    assert len(LINE) <= 180, len(LINE)

    target = Path("/output") if os.path.isdir("/output") else Path("output")
    target.mkdir(parents=True, exist_ok=True)
    destination = target / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    write_entry()
    print(f"{LINE} ({len(LINE)} chars)")
