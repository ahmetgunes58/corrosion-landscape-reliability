#!/usr/bin/env python3
"""Check the intended GitHub upload set for common public-release hazards."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from release_file_policy import iter_release_files

ROOT = Path(__file__).resolve().parents[2]
HARD_LIMIT = 100 * 1024 * 1024
WARNING_LIMIT = 50 * 1024 * 1024
TEXT_SUFFIXES = {
    ".md", ".txt", ".py", ".csv", ".tsv", ".yaml", ".yml", ".json",
    ".cff", ".bat", ".gitignore",
}
REQUIRED = {
    "README.md", ".gitignore", ".gitattributes", "LICENSE", "LICENSE-CODE", "LICENSE-DATA.md",
    "CITATION.cff", ".zenodo.json", "MANIFEST.tsv", "SHA256SUMS.tsv",
    "source_data/active_registry/pair_registry_v03.csv",
    "scripts/validation/validate_release.py",
}
EXPECTED_PLACEHOLDER_LOCATIONS = {
    ("RELEASE_METADATA.yaml", "PENDING_AFTER_REPOSITORY_CREATION"),
    ("RELEASE_METADATA.yaml", "PENDING_AFTER_DOI_RESERVATION"),
    ("docs/DATA_AVAILABILITY_TEMPLATE.md", "[GITHUB_URL]"),
    ("docs/DATA_AVAILABILITY_TEMPLATE.md", "[ZENODO_DOI]"),
    ("docs/SUBMISSION_LOCK_CHECKLIST.md", "[ZENODO_DOI]"),
    ("docs/REPOSITORY_UPLOAD_STEPS.md", "<ACCOUNT>"),
}
SECRET_PATTERNS = {
    "GitHub token": re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "generic credential": re.compile(
        r"(?i)(?:api[_-]?key|client[_-]?secret|password|access[_-]?token)\s*[:=]\s*[\"']?[A-Za-z0-9_./+\-=]{12,}"
    ),
}
ABSOLUTE_PATH_PATTERNS = {
    "Windows absolute path": re.compile(r"(?i)(?<![A-Za-z0-9_])[A-Z]:\\"),
    "user home path": re.compile(r"/(?:home|Users)/[^/\s]+"),
}
PLACEHOLDERS = [
    "PENDING_AFTER_REPOSITORY_CREATION", "PENDING_AFTER_DOI_RESERVATION",
    "[GITHUB_URL]", "[ZENODO_DOI]", "<ACCOUNT>",
]


def read_text(path: Path) -> str | None:
    if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {".gitignore", "CITATION.cff"}:
        return None
    try:
        return path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return None


def main() -> None:
    files = list(iter_release_files(ROOT))
    rels = {path.relative_to(ROOT).as_posix() for path in files}
    errors: list[str] = []
    warnings: list[str] = []

    missing = sorted(REQUIRED - rels - {"MANIFEST.tsv", "SHA256SUMS.tsv"})
    # Self-managed manifests are excluded from iter_release_files but must exist physically.
    for rel in ("MANIFEST.tsv", "SHA256SUMS.tsv"):
        if not (ROOT / rel).is_file():
            missing.append(rel)
    if missing:
        errors.append("missing required files: " + ", ".join(missing))

    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        size = path.stat().st_size
        if size >= HARD_LIMIT:
            errors.append(f"file >=100 MiB: {rel} ({size / 1024**2:.2f} MiB)")
        elif size >= WARNING_LIMIT:
            warnings.append(f"file >=50 MiB: {rel} ({size / 1024**2:.2f} MiB)")

        if path.suffix.lower() in {".exe", ".dll", ".so", ".dylib"}:
            errors.append(f"binary executable/library present: {rel}")
        if path.suffix.lower() == ".pdf" and not rel.startswith("figures/output_final/pdf/"):
            errors.append(f"unexpected PDF outside generated figure outputs: {rel}")

        text = read_text(path)
        if text is None:
            continue
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{label} pattern in {rel}")
        for label, pattern in ABSOLUTE_PATH_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{label} in {rel}")
        for placeholder in PLACEHOLDERS:
            if placeholder in text and (rel, placeholder) not in EXPECTED_PLACEHOLDER_LOCATIONS:
                # The allowlist ledger and this checker may enumerate expected placeholders.
                if rel not in {
                    "validation/EXPECTED_IDENTIFIER_PLACEHOLDERS.tsv",
                    "scripts/validation/check_upload_readiness.py",
                }:
                    errors.append(f"unexpected identifier placeholder {placeholder} in {rel}")

    try:
        zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
        if zenodo.get("version") != (ROOT / "VERSION.txt").read_text(encoding="utf-8").strip():
            errors.append(".zenodo.json version does not match VERSION.txt")
    except Exception as exc:
        errors.append(f"invalid .zenodo.json: {exc}")

    if errors:
        print("UPLOAD_READINESS=FAIL")
        for item in errors:
            print(item)
        sys.exit(1)

    largest = max(files, key=lambda p: p.stat().st_size)
    print("UPLOAD_READINESS=PASS")
    print(f"files={len(files)}")
    print(f"largest={largest.relative_to(ROOT).as_posix()} size_MiB={largest.stat().st_size / 1024**2:.2f}")
    print("secrets=none absolute_paths=none unexpected_placeholders=none")
    for item in warnings:
        print("WARNING", item)


if __name__ == "__main__":
    main()
