#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import csv
import hashlib
import sys

from release_file_policy import iter_release_files

ROOT = Path(__file__).resolve().parents[2]


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    with (ROOT / "SHA256SUMS.tsv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))

    listed = [row["path"] for row in rows]
    if len(listed) != len(set(listed)):
        print("CHECKSUM=FAIL\nduplicate path in SHA256SUMS.tsv")
        sys.exit(1)

    actual = {path.relative_to(ROOT).as_posix() for path in iter_release_files(ROOT)}
    listed_set = set(listed)
    coverage_errors = []
    if actual - listed_set:
        coverage_errors.append("missing from SHA256SUMS.tsv: " + ", ".join(sorted(actual - listed_set)))
    if listed_set - actual:
        coverage_errors.append("listed but absent/excluded: " + ", ".join(sorted(listed_set - actual)))

    failed = []
    for row in rows:
        path = ROOT / row["path"]
        if not path.is_file() or digest(path) != row["sha256"]:
            failed.append(row["path"])

    if coverage_errors or failed:
        print("CHECKSUM=FAIL")
        for item in coverage_errors:
            print(item)
        for item in failed:
            print(item)
        sys.exit(1)

    print(f"CHECKSUM=PASS files={len(rows)} coverage=complete")


if __name__ == "__main__":
    main()
