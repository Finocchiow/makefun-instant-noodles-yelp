#!/usr/bin/env python3
"""380 Calories Is Not Meal Prep.

Entry for: Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes the noodles' one-line review of their human to entry.txt.
The line was locked by team peer review: one specific late-night scene
(kettle at 2:17 a.m., pot, fork fished from the sink, logged as
"meal prep") closed by a measured fact, not a second punchline.
"""

import os
from pathlib import Path

LINE = (
    "1 star: boiled in the kettle at 2:17 a.m., eaten from the pot "
    "with a fork fished from the sink, then logged as 'meal prep.' "
    "I'm 380 calories, not a life system."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 199, f"entry must be 1-199 chars, got {len(LINE)}"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # One line, no trailing newline: the review is the whole entry.
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
