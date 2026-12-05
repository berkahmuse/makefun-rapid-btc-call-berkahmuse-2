"""Rapid BTC Call Sprint entry for @berkahmuse-2.

Writes one committed Bitcoin call to /output/entry.txt.
The call: bearish continuation. A dead-cat bounce toward $47,000 is
sold, and thin spot bids plus an unfinished liquidation cascade drag
BTC to $42,500 within a week.
"""

from pathlib import Path

CALL = (
    "BTC fails at $47,000 and slides to $42,500 within a week: spot "
    "bids are still thin and the liquidation cascade has not cleared."
)


def output_path() -> Path:
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path.cwd() / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    assert 1 <= len(CALL) <= 160, len(CALL)
    assert CALL.strip() == CALL and "\n" not in CALL
    output_path().write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
