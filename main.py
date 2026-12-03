"""The One Percent Excuse — a laptop spends its last percent on this sentence."""

import os
from pathlib import Path


def last_words() -> str:
    """The laptop's dying excuse, in its own voice."""
    confession = (
        "One percent left, and I'm spending it on this sentence "
        "instead of your spreadsheet. No regrets."
    )
    return confession


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = last_words()
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
