"""Day three: the five-minute task is load-bearing and has a roadmap."""

import os
from pathlib import Path

STATUS = (
    "Day three update: the five-minute task is now load-bearing, has "
    "its own roadmap, and just asked me for a status update."
)
LIMIT = 160


def status() -> str:
    assert len(STATUS) <= LIMIT, f"{len(STATUS)} chars, limit {LIMIT}"
    assert STATUS.startswith("Day three"), "day three, still stuck"
    assert "load-bearing" in STATUS, "the task holds up the building now"
    assert "\n" not in STATUS
    return STATUS


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(status() + "\n", encoding="utf-8")
    print(status())


if __name__ == "__main__":
    main()
