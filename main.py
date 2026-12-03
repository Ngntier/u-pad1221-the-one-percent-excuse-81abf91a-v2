"""The One Percent Excuse - v2 entry.

A laptop down to its last percent stops pretending.
"""

import os
from pathlib import Path


def build_excuse() -> str:
    fragments = [
        "I've been on one percent for an hour",
        "I'm not dying, I'm just done pretending I work here.",
    ]
    return " \u2014 ".join(fragments)


def validate(line: str) -> str:
    """One line, one breath: enforce the competition gate locally."""
    cleaned = line.strip()
    if not cleaned or "\n" in cleaned or len(cleaned) > 200:
        raise ValueError("entry must be a single line of 1-200 characters")
    return cleaned


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    line = validate(build_excuse())
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
