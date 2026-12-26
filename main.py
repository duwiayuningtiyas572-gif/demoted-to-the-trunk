#!/usr/bin/env python3
"""Demoted to the Trunk: the umbrella states its case in one sentence."""

import os
from pathlib import Path

EXCUSE = (
    "You replaced me with a $9 gas-station umbrella, demoted me to the "
    "car trunk, then opened me over your sister's wedding dress, so I "
    "flipped to defend my seniority."
)


def write_entry() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    staging = folder / ".entry-staging"
    staging.write_text(EXCUSE, encoding="utf-8")
    staging.chmod(0o644)
    staging.replace(target)


if __name__ == "__main__":
    write_entry()
