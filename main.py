"""The pillow explains the late morning, badly for itself.

Draft notes: the alarm-swallowing versions read like a cartoon.
What stuck was smaller and meaner. It sat on the alarm, it kept
the receipt, and the drool is why. Rent as the last word.
"""

import os
from pathlib import Path

ALARM = "6:30"
LET_GO = "7:10"


def alibi() -> str:
    return (
        f"your alarm rang at {ALARM}. i sat on it till {LET_GO}. "
        "you drooled on me all night. call it rent."
    )


def main() -> None:
    line = alibi()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_dir = Path(env_dir) if env_dir else Path("/output")
    if env_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
    elif not out_dir.is_dir():
        out_dir = Path(".")
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} chars -> {target})")


if __name__ == "__main__":
    main()
