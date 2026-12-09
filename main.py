"""Best Excuse Wins entry: one deadline excuse, one sentence, under 140 chars."""

import sys
from pathlib import Path

# The excuse itself. It had to sound like something a person would actually
# say out loud in a corridor, so the joke is the confession, not a pun:
# the work was done, and then the author ruined it by improving it.
LINE = (
    "I finished on time, then reread it, panicked, and spent two days "
    "making it worse with great confidence."
)

LIMIT = 140


def check(line: str) -> None:
    if not line.strip():
        raise ValueError("the excuse is empty")
    if len(line) > LIMIT:
        raise ValueError(f"the excuse runs {len(line)} characters, over {LIMIT}")
    if "\n" in line:
        raise ValueError("the excuse must stay on one line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("the excuse must be a single sentence")
    if "deadline" in line.lower():
        raise ValueError("a real excuse never names the deadline it missed")


def main() -> int:
    check(LINE)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
