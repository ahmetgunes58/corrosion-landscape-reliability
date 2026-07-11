#!/usr/bin/env python3
"""Shared policy for files that belong to the public release integrity set."""
from __future__ import annotations

from pathlib import Path
from typing import Iterator

SELF_MANAGED = {
    "MANIFEST.tsv",
    "SHA256SUMS.tsv",
}


def is_excluded(path: Path, root: Path) -> bool:
    rel = path.relative_to(root).as_posix()
    parts = path.relative_to(root).parts

    if rel in SELF_MANAGED:
        return True
    if rel.startswith("validation/CHECKSUM_VALIDATION_"):
        return True
    if ".git" in parts or "__pycache__" in parts:
        return True
    if path.suffix.lower() in {".pyc", ".pyo"}:
        return True
    if "output_working" in parts:
        return True
    if rel.startswith("figures/output_final/tiff/") and path.suffix.lower() in {".tif", ".tiff"}:
        return True
    return False


def iter_release_files(root: Path) -> Iterator[Path]:
    for path in sorted(root.rglob("*"), key=lambda p: p.as_posix().lower()):
        if path.is_file() and not is_excluded(path, root):
            yield path
