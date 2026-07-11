#!/usr/bin/env python3
"""Regenerate MANIFEST.tsv and SHA256SUMS.tsv for the intended public release set."""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path

from release_file_policy import iter_release_files

ROOT = Path(__file__).resolve().parents[2]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    files = list(iter_release_files(ROOT))

    with (ROOT / "MANIFEST.tsv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "size_bytes"], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for path in files:
            writer.writerow({
                "path": path.relative_to(ROOT).as_posix(),
                "size_bytes": path.stat().st_size,
            })

    with (ROOT / "SHA256SUMS.tsv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["sha256", "path"], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for path in files:
            writer.writerow({
                "sha256": sha256(path),
                "path": path.relative_to(ROOT).as_posix(),
            })

    print(f"MANIFEST_REBUILT files={len(files)}")


if __name__ == "__main__":
    main()
