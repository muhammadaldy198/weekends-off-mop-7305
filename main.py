# SPDX-License-Identifier: MIT
from pathlib import Path

LINE = "My robot vacuum negotiated weekends off, so on weekends I mop the square under the sink myself."
# ponytail: single hardcoded line shipped; add configurability only if gate changes.
# The vacuum took weekends off by negotiation; the owner takes the Saturday
# shift at the square under the sink that the robot never reaches.
# Pivot is the person at the end ("myself"), not a small object: the
# concrete square sits mid-line so the reader pictures the chore, then the
# role reversal lands on the owner taking the robot's shift.


def main() -> None:
    assert 1 <= len(LINE) <= 240 and LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.startswith("My robot vacuum negotiated weekends off")
    assert LINE.endswith("myself.")
    assert "under the sink myself" in LINE
    assert "pays rent" not in LINE and "has opinions" not in LINE and "moved in" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
