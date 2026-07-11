#!/usr/bin/env python3
"""Align active release metadata for CLR correction release v1.0.1.

The script intentionally leaves historical v1.0.0/rc3 provenance files unchanged.
Run from the repository root.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

VERSION = "1.0.1"
TAG = "v1.0.1"
NEW_DOI = "10.5281/zenodo.21314253"
NEW_DOI_URL = f"https://doi.org/{NEW_DOI}"
OLD_DOI = "10.5281/zenodo.21309691"
OLD_DOI_URL = f"https://doi.org/{OLD_DOI}"
CONCEPT_DOI = "10.5281/zenodo.21309690"
REPO_URL = "https://github.com/ahmetgunes58/corrosion-landscape-reliability"
DATE = "2026-07-11"


def read_utf8(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def normalize_newlines(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def replace_required(text: str, old: str, new: str, label: str) -> str:
    if old in text:
        return text.replace(old, new)
    if new in text:
        return text
    raise RuntimeError(f"Expected text not found in {label}: {old!r}")


def patch_readme(text: str) -> str:
    text = normalize_newlines(text)
    text = replace_required(text, "Version: **1.0.0**", "Version: **1.0.1**", "README.md")
    text = replace_required(
        text,
        "Status: **Final release metadata prepared; GitHub public; Zenodo DOI reserved; v1.0.0 tag and Zenodo publication pending**",
        "Status: **Correction release v1.0.1; Fe4 direction-audit labels corrected with regression validation**",
        "README.md",
    )
    text = replace_required(
        text,
        f"- Versioned Zenodo DOI: {OLD_DOI_URL}",
        f"- Versioned Zenodo DOI: {NEW_DOI_URL}",
        "README.md",
    )
    text = replace_required(text, "- Release tag: `v1.0.0`", "- Release tag: `v1.0.1`", "README.md")
    text = replace_required(
        text,
        "The Zenodo DOI is reserved for the v1.0.0 archive and becomes registered when the draft record is published.",
        (
            f"Version 1.0.1 is the correction release associated with {NEW_DOI_URL}. "
            f"The immutable v1.0.0 archive remains available at {OLD_DOI_URL}."
        ),
        "README.md",
    )

    marker = "## Correction in v1.0.1"
    if marker not in text:
        block = f"""

## Correction in v1.0.1

Version 1.0.1 corrects the Fe4 direction-audit ground-truth labels. In v1.0.0,
`observed_higher_IE` was carried as `i` for every Fe4 row instead of being derived
from `IE_i` and `IE_j`. The Fe4 interaction energies and selected orientations are
unchanged. The corrected Fe4 result is 3/7 OK in both neutral and lowest-energy
protonated states; MC02, MC04, MC05 and MC12 are wrong, while MC06, MC07 and MC08
are correct. The descriptor audit (864 calls), cliff-control statistics, finite
Fe(110)-like sentinel, r2SCAN-3c sentinel and MC02-specific figure content are
unchanged. Full scope and provenance are documented in
`source_data/adsorption_proxy/fe4/FE4_DIRECTION_CORRECTION_v1.0.1.md`.
"""
        text = text.rstrip() + block.rstrip() + "\n"
    return text.rstrip() + "\n"


def release_metadata_yaml() -> str:
    return f'''release_name: "Corrosion Landscape Reliability"
release_version: "{VERSION}"
prepared: "{DATE}"
status: "Correction release v1.0.1; Fe4 direction-audit labels corrected with regression validation"
repository_name: "corrosion-landscape-reliability"
release_tag: "{TAG}"
github_url: "{REPO_URL}"
zenodo_doi: "{NEW_DOI}"
zenodo_url: "{NEW_DOI_URL}"
zenodo_doi_status: "version-specific DOI for correction release v1.0.1"
zenodo_concept_doi: "{CONCEPT_DOI}"
previous_version_doi: "{OLD_DOI}"
correction_scope: "Fe4 observed-direction labels, derived summaries, master evidence and regression validation"
manuscript_target: "Journal of Molecular Liquids"
author: "Ahmet Güneş"
orcid: "0000-0003-0966-4025"
code_license: "MIT"
data_documentation_license: "CC BY 4.0"
figure_layer: "v13 standardized final outputs; MC02-specific figure content unchanged"
scientific_scope: "condition-matched, pair-resolved local descriptor/proxy direction-reliability audit"
'''


def citation_cff() -> str:
    return f'''cff-version: 1.2.0
message: "Please cite the versioned Zenodo record and the associated manuscript."
title: "Corrosion Landscape Reliability: data, scripts and figures for local descriptor-reliability mapping"
type: dataset
version: {VERSION}
date-released: {DATE}
doi: "{NEW_DOI}"
url: "{NEW_DOI_URL}"
repository-code: "{REPO_URL}"
authors:
  - family-names: "Güneş"
    given-names: "Ahmet"
    orcid: "https://orcid.org/0000-0003-0966-4025"
    affiliation: "National Defence University, Turkish Naval Academy, Department of Basic Sciences, 34942 Tuzla, Istanbul, Türkiye"
keywords:
  - corrosion inhibitors
  - activity cliffs
  - descriptor reliability
  - local applicability domain
  - GFN2-xTB
  - adsorption-aware proxy
  - r2SCAN-3c
license: CC-BY-4.0
'''


def zenodo_json() -> str:
    payload = {
        "title": "Corrosion Landscape Reliability: data, scripts and figures for local descriptor-reliability mapping",
        "upload_type": "dataset",
        "description": (
            "Frozen curated tables, validation code, standardized v13 scripted figures and provenance supporting "
            "a condition-matched, pair-resolved, activity-cliff-aware local descriptor/proxy reliability diagnostic "
            "for corrosion-inhibitor micro-series. Version 1.0.1 corrects the Fe4 observed-direction labels and "
            "derived summaries while leaving the interaction energies, selected orientations, descriptor audit, "
            "cliff-control statistics, Fe(110)-like sentinel, r2SCAN-3c sentinel and MC02-specific figure content unchanged. "
            "The release does not claim global cliff-enriched descriptor failure, a universal p-NO2 rule, periodic "
            "adsorption thermodynamics or a full-corpus DFT benchmark."
        ),
        "creators": [
            {
                "name": "Güneş, Ahmet",
                "affiliation": "National Defence University, Turkish Naval Academy, Department of Basic Sciences, 34942 Tuzla, Istanbul, Türkiye",
                "orcid": "0000-0003-0966-4025",
            }
        ],
        "keywords": [
            "corrosion inhibitors",
            "activity cliffs",
            "descriptor reliability",
            "local applicability domain",
            "GFN2-xTB",
            "adsorption-aware proxy",
            "r2SCAN-3c",
        ],
        "license": "cc-by-4.0",
        "version": VERSION,
        "publication_date": DATE,
        "notes": (
            f"Correction release. Version-specific DOI: {NEW_DOI}. Previous immutable version: {OLD_DOI}. "
            "The Fe4 observed-direction labels, derived summaries, master-evidence interpretation and regression "
            "validation were corrected. Data, documentation and provenance are CC BY 4.0. Code is additionally "
            "distributed under the MIT License. Third-party executables and copyrighted literature PDFs are not included."
        ),
        "related_identifiers": [
            {
                "identifier": REPO_URL,
                "relation": "isSupplementTo",
                "scheme": "url",
                "resource_type": "software",
            }
        ],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def patch_data_availability(text: str) -> str:
    text = normalize_newlines(text)
    old = f"{OLD_DOI_URL} (release v1.0.0)"
    new = f"{NEW_DOI_URL} (correction release v1.0.1)"
    return replace_required(text, old, new, "docs/DATA_AVAILABILITY_TEMPLATE.md")


def patch_submission_checklist(text: str) -> str:
    text = normalize_newlines(text)
    replacements = [
        ("Create tag/release `v1.0.0`.", "Create tag/release `v1.0.1`."),
        ("Create a manual Zenodo draft for the v1.0.0 release archive.", "Create a Zenodo new-version draft for the v1.0.1 correction archive."),
        (f"Reserve the version-specific DOI: {OLD_DOI_URL}.", f"Reserve the version-specific DOI: {NEW_DOI_URL}."),
    ]
    for old, new in replacements:
        if old in text:
            text = text.replace(old, new)
        elif new not in text:
            raise RuntimeError(f"Expected checklist text not found: {old!r}")
    return text


def patch_release_notes(text: str) -> str:
    text = normalize_newlines(text)
    marker = "# Release notes — v1.0.1"
    if marker in text:
        return text
    section = f'''# Release notes — v1.0.1

Release date: {DATE}

## Correction

- Corrected the Fe4 `observed_higher_IE` labels by deriving the experimental winner from `IE_i` and `IE_j` rather than carrying a constant `i` label.
- Recomputed the Fe4 audit, interpreted table, aggregate summary and pair-stability summary.
- Corrected Fe4 result: 3/7 OK in both neutral and lowest-energy protonated states; wrong pairs MC02, MC04, MC05 and MC12.
- Updated the master-evidence table and summary to distinguish Fe4 from finite Fe(110)-like outcomes.
- Added deterministic correction scripts and regression validation based on raw IE and Fe4 interaction energies.
- Unchanged: Fe4 interaction energies and orientations, 864-call descriptor audit, cliff-control/Holm results, finite Fe(110)-like sentinel, r2SCAN-3c sentinel and MC02-specific figure content.

## Identifiers

- Version-specific Zenodo DOI: {NEW_DOI_URL}
- Previous immutable v1.0.0 DOI: {OLD_DOI_URL}
- Release tag: `{TAG}`

---

'''
    return section + text.lstrip()


def correction_notice() -> str:
    return f'''# Correction notice — v1.0.1

Version 1.0.1 corrects the Fe4 direction-audit ground-truth labels in the
v1.0.0 release. The v1.0.0 Fe4 table carried `observed_higher_IE = i` for
every row instead of deriving the experimental winner from `IE_i` and
`IE_j`.

The Fe4 interaction energies and selected orientations are unchanged. The
corrected result is 3/7 OK in both neutral and lowest-energy protonated
states. MC02, MC04, MC05 and MC12 are wrong; MC06, MC07 and MC08 are correct.

The correction propagates to the Fe4 audit and summaries, master-evidence
interpretation and release regression validation. It does not change the
864-call descriptor audit, cliff-control/Holm results, finite Fe(110)-like
sentinel, r2SCAN-3c sentinel or MC02-specific figure content.

- Correction release DOI: {NEW_DOI_URL}
- Previous immutable release DOI: {OLD_DOI_URL}
- Concept DOI: https://doi.org/{CONCEPT_DOI}
'''


def build_plan(root: Path) -> dict[Path, str]:
    required = [
        "README.md",
        "VERSION.txt",
        "RELEASE_METADATA.yaml",
        "CITATION.cff",
        ".zenodo.json",
        "docs/DATA_AVAILABILITY_TEMPLATE.md",
        "docs/RELEASE_NOTES.md",
        "docs/SUBMISSION_LOCK_CHECKLIST.md",
    ]
    missing = [name for name in required if not (root / name).is_file()]
    if missing:
        raise RuntimeError(f"Run from repository root; missing: {', '.join(missing)}")

    plan: dict[Path, str] = {}
    plan[root / "README.md"] = patch_readme(read_utf8(root / "README.md"))
    plan[root / "VERSION.txt"] = VERSION + "\n"
    plan[root / "RELEASE_METADATA.yaml"] = release_metadata_yaml()
    plan[root / "CITATION.cff"] = citation_cff()
    plan[root / ".zenodo.json"] = zenodo_json()
    plan[root / "docs/DATA_AVAILABILITY_TEMPLATE.md"] = patch_data_availability(
        read_utf8(root / "docs/DATA_AVAILABILITY_TEMPLATE.md")
    )
    plan[root / "docs/RELEASE_NOTES.md"] = patch_release_notes(
        read_utf8(root / "docs/RELEASE_NOTES.md")
    )
    plan[root / "docs/SUBMISSION_LOCK_CHECKLIST.md"] = patch_submission_checklist(
        read_utf8(root / "docs/SUBMISSION_LOCK_CHECKLIST.md")
    )
    plan[root / "docs/CORRECTION_NOTICE_v1.0.1.md"] = correction_notice()
    return plan


def validate_plan(root: Path, plan: dict[Path, str]) -> None:
    by_rel = {path.relative_to(root).as_posix(): text for path, text in plan.items()}

    active_no_old = [
        "VERSION.txt",
        "CITATION.cff",
        "docs/DATA_AVAILABILITY_TEMPLATE.md",
        "docs/SUBMISSION_LOCK_CHECKLIST.md",
    ]
    for rel in active_no_old:
        text = by_rel[rel]
        if OLD_DOI in text or "v1.0.0" in text or "1.0.0" in text:
            raise RuntimeError(f"Stale active release identifier remains in {rel}")

    # RELEASE_METADATA.yaml and .zenodo.json intentionally retain the previous
    # immutable DOI/version only in correction-history fields/notes.
    release_meta = by_rel["RELEASE_METADATA.yaml"]
    required_release_lines = [
        f'release_version: "{VERSION}"',
        f'release_tag: "{TAG}"',
        f'zenodo_doi: "{NEW_DOI}"',
        f'previous_version_doi: "{OLD_DOI}"',
    ]
    for line in required_release_lines:
        if line not in release_meta:
            raise RuntimeError(f"Required release metadata line missing: {line}")

    for rel in ["VERSION.txt", "RELEASE_METADATA.yaml", "CITATION.cff", ".zenodo.json", "README.md"]:
        if VERSION not in by_rel[rel]:
            raise RuntimeError(f"Version {VERSION} missing from {rel}")

    for rel in ["RELEASE_METADATA.yaml", "CITATION.cff", ".zenodo.json", "README.md", "docs/DATA_AVAILABILITY_TEMPLATE.md"]:
        if NEW_DOI not in by_rel[rel]:
            raise RuntimeError(f"New DOI missing from {rel}")

    if "publication pending" in by_rel["README.md"] or "publication pending" in by_rel["RELEASE_METADATA.yaml"]:
        raise RuntimeError("Time-sensitive pending language remains in active metadata")

    for rel in ["RELEASE_METADATA.yaml", "CITATION.cff", ".zenodo.json"]:
        if "G├" in by_rel[rel] or "T├" in by_rel[rel]:
            raise RuntimeError(f"Mojibake remains in {rel}")


def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Show planned changes without writing")
    mode.add_argument("--write", action="store_true", help="Write aligned metadata files")
    args = parser.parse_args()

    root = Path.cwd().resolve()
    try:
        plan = build_plan(root)
        validate_plan(root, plan)
    except Exception as exc:
        print(f"METADATA_ALIGNMENT=FAIL: {exc}", file=sys.stderr)
        return 1

    changed: list[Path] = []
    for path, new_text in plan.items():
        old_text = read_utf8(path) if path.exists() else ""
        if normalize_newlines(old_text) != normalize_newlines(new_text):
            changed.append(path)

    print("RELEASE_METADATA_ALIGNMENT_CHECK=PASS")
    print(f"version={VERSION}")
    print(f"release_tag={TAG}")
    print(f"version_doi={NEW_DOI}")
    print(f"concept_doi={CONCEPT_DOI}")
    print(f"files_with_planned_changes={len(changed)}")
    for path in plan:
        state = "UPDATE" if path in changed else "UNCHANGED"
        print(f"PLAN={state} {path.relative_to(root).as_posix()}")

    if args.check:
        print("MODE=CHECK_ONLY no files written")
        return 0

    for path in changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(plan[path], encoding="utf-8", newline="\n")
    print("MODE=WRITE files updated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
