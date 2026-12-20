#!/usr/bin/env python3
"""Household emergency protocol for when the Wi-Fi dies completely.

Writes the single-sentence backup plan to /output/entry.txt.
"""

import shutil
from pathlib import Path

ENTRY = (
    "If the Wi-Fi dies completely, we declare a household emergency, "
    "appoint the cat Head of Communications, and slide handwritten memes "
    "under the bathroom door until someone replies \u201cseen\u201d out loud."
)


def prepare_output_dir(output_dir: Path) -> None:
    """Create the output directory and clear only its contents."""
    output_dir.mkdir(parents=True, exist_ok=True)
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    output_dir = Path("/output")
    prepare_output_dir(output_dir)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
