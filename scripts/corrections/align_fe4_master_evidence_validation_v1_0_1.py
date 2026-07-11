#!/usr/bin/env python3
"""Align CLR master-evidence and validation layers with the Fe4 v1.0.1 correction.

Run from the repository root:
    python -B scripts/corrections/align_fe4_master_evidence_validation_v1_0_1.py --check
    python -B scripts/corrections/align_fe4_master_evidence_validation_v1_0_1.py --write

The script is idempotent and uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import csv
import io
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MASTER_TABLE = ROOT / "source_data" / "master_evidence" / "master_evidence_table_v03c.csv"
MASTER_SUMMARY = ROOT / "source_data" / "master_evidence" / "master_evidence_summary_v03c.csv"
VALIDATOR = ROOT / "scripts" / "validation" / "validate_release.py"
FE4_REBUILDER = ROOT / "scripts" / "corrections" / "rebuild_fe4_direction_audit_v1_0_1.py"
CORRECTION_NOTE = (
    ROOT
    / "source_data"
    / "adsorption_proxy"
    / "fe4"
    / "FE4_DIRECTION_CORRECTION_v1.0.1.md"
)
FE4_AUDIT = (
    ROOT
    / "source_data"
    / "adsorption_proxy"
    / "fe4"
    / "fe4_adsorption_direction_audit_main_cliffs_v03.csv"
)

MASTER_PATCHES: dict[str, dict[str, str]] = {
    "MC04": {
        "recommended_text_placement_v03c": (
            "MAIN_MIXED_DESCRIPTOR_FAIL_FE4_FAIL_FE110_OK_AND_DFT_FAIL_HOMO_OK"
        ),
        "claim_scope_v03c": (
            "mixed evidence: xTB molecular descriptor failure; Fe4 wrong, "
            "Fe110-like correct; DFT gap/LUMO wrong and HOMO correct"
        ),
        "evidence_interpretation": "descriptor-failure-dominant",
        "pair_level_verdict_note_v03c": (
            "Mixed local reliability: xTB gap and DFT gap/LUMO fail while HOMO "
            "succeeds; Fe4 is wrong whereas Fe110-like is correct. Use as a "
            "cross-model disagreement example."
        ),
        "dft_pair_interpretation_v03c": (
            "DFT frontier pattern is mixed: gap/LUMO wrong and HOMO correct. "
            "Fe4 is wrong while Fe110-like is correct, exposing finite-cluster "
            "model disagreement."
        ),
        "Fe4_direction_call": "WRONG_both_states",
        "Fe4_neutral_OK_label": "WRONG",
        "Fe4_protonated_lowest_OK_label": "WRONG",
        "pair_level_verdict_note": (
            "Strong Upadhyay cliff: molecular gap and Fe4 fail, whereas "
            "Fe110-like is correct; the model layers disagree."
        ),
    },
    "MC05": {
        "recommended_text_placement_v03c": (
            "MAIN_MIXED_DESCRIPTOR_SUCCESS_FE4_FAIL_FE110_OK_DFT_FRONTIER_MIXED"
        ),
        "claim_scope_v03c": (
            "model-sensitive contrast: xTB descriptor battery mostly aligned; "
            "Fe4 wrong, Fe110-like correct; DFT gap/LUMO wrong and HOMO correct"
        ),
        "evidence_interpretation": "mixed/local-reliability",
        "pair_level_verdict_note_v03c": (
            "The xTB descriptor battery is largely aligned, but Fe4 is wrong, "
            "Fe110-like is correct, and the DFT frontier layer is mixed. Keep as "
            "a model-sensitive contrast, not a global success anchor."
        ),
        "dft_pair_interpretation_v03c": (
            "xTB descriptor calls are mostly aligned, but Fe4 fails and "
            "Fe110-like succeeds; DFT gap/LUMO are wrong while HOMO is correct."
        ),
        "Fe4_direction_call": "WRONG_both_states",
        "Fe4_neutral_OK_label": "WRONG",
        "Fe4_protonated_lowest_OK_label": "WRONG",
        "pair_level_verdict_note": (
            "Strong Upadhyay cliff: descriptor calls are mostly aligned, Fe4 "
            "fails, Fe110-like succeeds, and DFT frontier directions are mixed."
        ),
    },
    "MC12": {
        "recommended_text_placement_v03c": (
            "MAIN_SUPPORT_PRAJILA_MODEL_SENSITIVE_SUCCESS_CONTROL_DFT_GAP_HOMO_OK"
        ),
        "claim_scope_v03c": (
            "Prajila molecular/DFT success control with Fe4 failure and "
            "Fe110-like success"
        ),
        "evidence_interpretation": "descriptor-success/mixed",
        "pair_level_verdict_note_v03c": (
            "Prajila control: xTB and DFT gap/HOMO support the observed direction, "
            "Fe110-like is correct, but Fe4 is wrong. Use as a model-sensitive "
            "success control with a small-series caveat."
        ),
        "dft_pair_interpretation_v03c": (
            "DFT gap/HOMO and Fe110-like support the observed direction, while "
            "LUMO and Fe4 disagree; useful model-sensitive support control."
        ),
        "Fe4_direction_call": "WRONG_both_states",
        "Fe4_neutral_OK_label": "WRONG",
        "Fe4_protonated_lowest_OK_label": "WRONG",
        "pair_level_verdict_note": (
            "Prajila strict-MMP success control at molecular/DFT and Fe110-like "
            "layers; Fe4 disagrees."
        ),
    },
}

EXPECTED_FE4 = {
    "MC02": "WRONG",
    "MC04": "WRONG",
    "MC05": "WRONG",
    "MC06": "OK",
    "MC07": "OK",
    "MC08": "OK",
    "MC12": "WRONG",
}

SUMMARY_REPLACEMENTS = {
    "MC04 DFT sentinel": (
        "gap=WRONG; HOMO=OK; LUMO=WRONG",
        "DFT frontier pattern is mixed: gap/LUMO wrong and HOMO correct. Fe4 is "
        "wrong while Fe110-like is correct, exposing finite-cluster model disagreement.",
    ),
    "MC05 DFT sentinel": (
        "gap=WRONG; HOMO=OK; LUMO=WRONG",
        "The xTB descriptor battery is mostly aligned, but Fe4 is wrong, "
        "Fe110-like is correct and the DFT frontier layer is mixed; keep as a "
        "model-sensitive contrast, not a failure or success anchor.",
    ),
    "MC12 DFT sentinel": (
        "gap=OK; HOMO=OK; LUMO=WRONG",
        "DFT gap/HOMO and Fe110-like support the observed direction, while LUMO "
        "and Fe4 disagree; retain as a model-sensitive support control with a "
        "small-series caveat.",
    ),
}

FE4_VALIDATION_BLOCK = '''# BEGIN FE4 v1.0.1 regression invariants
fe4 = rows("source_data/adsorption_proxy/fe4/fe4_adsorption_direction_audit_main_cliffs_v03.csv")
fe4_summary = rows("source_data/adsorption_proxy/fe4/fe4_adsorption_direction_summary_v03.csv")
fe4_stability = rows("source_data/adsorption_proxy/fe4/fe4_pair_level_stability_summary_v03.csv")
pair_by_key = {(r["series_id"], r["compound_i"], r["compound_j"]): r for r in pair}
expected_fe4_wrong = {"MC02", "MC04", "MC05", "MC12"}

for state in ("neutral", "protonated_lowest"):
    state_rows = [r for r in fe4 if r["state"] == state]
    require(len(state_rows) == 7, f"Fe4 row count {state}")

    for row in state_rows:
        key = (row["series_id"], row["compound_i"], row["compound_j"])
        require(key in pair_by_key, f"Fe4 pair missing from registry: {key}")
        pair_row = pair_by_key[key]

        ie_i = float(pair_row["IE_i"])
        ie_j = float(pair_row["IE_j"])
        require(ie_i != ie_j, f"Fe4 IE tie: {row['selection_id']} {state}")
        observed = "i" if ie_i > ie_j else "j"

        eint_i = float(row["Eint_i_eV"])
        eint_j = float(row["Eint_j_eV"])
        require(eint_i != eint_j, f"Fe4 Eint tie: {row['selection_id']} {state}")
        predicted = "i" if eint_i < eint_j else "j"
        expected_ok = observed == predicted

        require(row["observed_higher_IE"] == observed, f"Fe4 observed winner {row['selection_id']} {state}")
        require(row["predicted_higher_by_Fe4_proxy"] == predicted, f"Fe4 predicted winner {row['selection_id']} {state}")
        require((row["direction_OK_vs_IE"].lower() == "true") == expected_ok, f"Fe4 direction call {row['selection_id']} {state}")

    wrong_ids = {
        r["selection_id"]
        for r in state_rows
        if r["direction_OK_vs_IE"].lower() == "false"
    }
    n_ok = sum(r["direction_OK_vs_IE"].lower() == "true" for r in state_rows)
    require(n_ok == 3 and wrong_ids == expected_fe4_wrong, f"Fe4 corrected summary {state}")

    summary_row = [r for r in fe4_summary if r["state"] == state]
    require(len(summary_row) == 1, f"Fe4 summary row {state}")
    summary_row = summary_row[0]
    require(
        int(summary_row["n_pairs"]) == 7
        and int(summary_row["n_OK"]) == 3
        and int(summary_row["n_WRONG"]) == 4
        and near(summary_row["OK_rate"], 3 / 7),
        f"Fe4 summary file {state}",
    )

stability_by_id = {r["selection_id"]: r for r in fe4_stability}
require(set(stability_by_id) == set(EXPECTED_FE4_IDS := {"MC02", "MC04", "MC05", "MC06", "MC07", "MC08", "MC12"}), "Fe4 stability IDs")
for selection_id in EXPECTED_FE4_IDS:
    row = stability_by_id[selection_id]
    expected_wrong = selection_id in expected_fe4_wrong
    require(int(row["n_states"]) == 2, f"Fe4 stability state count {selection_id}")
    require(int(row["n_OK"]) == (0 if expected_wrong else 2), f"Fe4 stability OK count {selection_id}")
    require(int(row["n_WRONG"]) == (2 if expected_wrong else 0), f"Fe4 stability wrong count {selection_id}")
    expected_label = "Fe4_proxy_direction_stable_WRONG" if expected_wrong else "Fe4_proxy_direction_stable_OK"
    require(row["interpretation"] == expected_label, f"Fe4 stability label {selection_id}")
# END FE4 v1.0.1 regression invariants
'''

MASTER_VALIDATION_BLOCK = '''# BEGIN FE4 v1.0.1 master-evidence alignment
expected_master_fe4 = {
    "MC02": "WRONG",
    "MC04": "WRONG",
    "MC05": "WRONG",
    "MC06": "OK",
    "MC07": "OK",
    "MC08": "OK",
    "MC12": "WRONG",
}
master_by_id = {r["selection_id"]: r for r in master}
for selection_id, expected_label in expected_master_fe4.items():
    require(selection_id in master_by_id, f"master evidence missing {selection_id}")
    row = master_by_id[selection_id]
    expected_call = "OK_both_states" if expected_label == "OK" else "WRONG_both_states"
    require(row["Fe4_direction_call"] == expected_call, f"master Fe4 call {selection_id}")
    require(row["Fe4_neutral_OK_label"] == expected_label, f"master Fe4 neutral {selection_id}")
    require(row["Fe4_protonated_lowest_OK_label"] == expected_label, f"master Fe4 protonated {selection_id}")

for selection_id in ("MC04", "MC05", "MC12"):
    row = master_by_id[selection_id]
    narrative = " ".join(
        row.get(key, "")
        for key in (
            "claim_scope_v03c",
            "pair_level_verdict_note_v03c",
            "dft_pair_interpretation_v03c",
            "pair_level_verdict_note",
        )
    ).lower()
    require("adsorption proxies recover" not in narrative, f"stale proxy-recovery narrative {selection_id}")
    require("fe4" in narrative, f"missing Fe4 narrative {selection_id}")
# END FE4 v1.0.1 master-evidence alignment
'''

CLEAN_NOTE = """# Fe4 direction-audit correction - v1.0.1

## Root cause

The v1.0.0 Fe4 direction-audit table carried `observed_higher_IE = i`
for every row instead of deriving the experimental winner from `IE_i`
and `IE_j`. The Fe4 interaction energies and orientation selections were
not changed.

## Corrected logic

- Experimental winner: the higher of `IE_i` and `IE_j`.
- Fe4-predicted winner: the more negative of `Eint_i_eV` and `Eint_j_eV`.
- Direction call: equality of the experimental and Fe4-predicted winners.

## Corrected result

Both neutral and lowest-energy protonated states give 3/7 OK (0.4286).
The wrong pairs are MC02, MC04, MC05 and MC12; the correct pairs are
MC06, MC07 and MC08.

## Scope of the correction

The correction updates the Fe4 audit, interpreted table, aggregate summary,
pair-stability summary, next-action note, master-evidence table, master-evidence
summary and release validation invariants. The descriptor audit, cliff-control
statistics, Fe(110)-like sentinel, r2SCAN-3c sentinel and MC02-specific figure
content are unchanged.

Because the Fe4 and Fe(110)-like proxy sets contain only seven and six pairs,
respectively, their OK-rates are diagnostic stress-test summaries rather than
accuracy estimates for finite-cluster adsorption models.
"""


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise AssertionError(f"Missing CSV header: {path}")
        return list(reader.fieldnames), list(reader)


def csv_text(fieldnames: list[str], rows: list[dict[str, str]]) -> str:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({key: row.get(key, "") for key in fieldnames})
    return buffer.getvalue()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def validate_corrected_fe4() -> None:
    _, rows = read_csv(FE4_AUDIT)
    require(len(rows) == 14, "Fe4 audit must contain 14 rows")
    for state in ("neutral", "protonated_lowest"):
        state_rows = [row for row in rows if row["state"] == state]
        wrong = {
            row["selection_id"]
            for row in state_rows
            if row["direction_OK_vs_IE"].lower() == "false"
        }
        n_ok = sum(row["direction_OK_vs_IE"].lower() == "true" for row in state_rows)
        require(len(state_rows) == 7, f"Fe4 row count {state}")
        require(n_ok == 3, f"Fe4 OK count {state}")
        require(wrong == {"MC02", "MC04", "MC05", "MC12"}, f"Fe4 wrong set {state}")


def patch_master_table() -> str:
    fieldnames, rows = read_csv(MASTER_TABLE)
    by_id = {row["selection_id"]: row for row in rows}
    for selection_id, updates in MASTER_PATCHES.items():
        require(selection_id in by_id, f"Missing master-evidence row: {selection_id}")
        for key, value in updates.items():
            require(key in fieldnames, f"Missing master-evidence column: {key}")
            by_id[selection_id][key] = value

    for selection_id, expected in EXPECTED_FE4.items():
        require(selection_id in by_id, f"Missing Fe4 master row: {selection_id}")
        row = by_id[selection_id]
        expected_call = "OK_both_states" if expected == "OK" else "WRONG_both_states"
        require(row["Fe4_direction_call"] == expected_call, f"Master Fe4 call {selection_id}")
        require(row["Fe4_neutral_OK_label"] == expected, f"Master Fe4 neutral {selection_id}")
        require(row["Fe4_protonated_lowest_OK_label"] == expected, f"Master Fe4 protonated {selection_id}")

    stale = []
    for selection_id in ("MC04", "MC05", "MC12"):
        row = by_id[selection_id]
        joined = " ".join(row.values()).lower()
        if "adsorption proxies recover" in joined:
            stale.append(selection_id)
    require(not stale, f"Stale proxy-recovery narrative remains: {stale}")
    return csv_text(fieldnames, rows)


def patch_master_summary() -> str:
    fieldnames, rows = read_csv(MASTER_SUMMARY)
    require(fieldnames == ["item", "value", "interpretation"], "Unexpected master summary header")

    filtered = [
        row
        for row in rows
        if row["item"] not in {"Fe4 corrected direction audit", "Fe4 vs Fe110-like overlap"}
    ]
    for row in filtered:
        if row["item"] in SUMMARY_REPLACEMENTS:
            row["value"], row["interpretation"] = SUMMARY_REPLACEMENTS[row["item"]]

    insert_at = next(
        (index for index, row in enumerate(filtered) if row["item"] == "cliff vs non-cliff guardrail"),
        len(filtered),
    )
    extra_rows = [
        {
            "item": "Fe4 corrected direction audit",
            "value": "neutral 3/7; protonated 3/7",
            "interpretation": (
                "Wrong pairs are MC02, MC04, MC05 and MC12. Treat this small "
                "set as a directional stress test, not a finite-cluster accuracy benchmark."
            ),
        },
        {
            "item": "Fe4 vs Fe110-like overlap",
            "value": "2/6 agree; 4/6 disagree",
            "interpretation": (
                "The proxies converge on failure at MC02 and on success at MC08; "
                "the other four shared pairs are model-sensitive."
            ),
        },
    ]
    filtered[insert_at:insert_at] = extra_rows
    require(any(row["item"] == "Fe4 corrected direction audit" for row in filtered), "Missing Fe4 summary row")
    return csv_text(fieldnames, filtered)


def patch_validator(text: str) -> str:
    if "# BEGIN FE4 v1.0.1 regression invariants" not in text:
        pattern = re.compile(
            r'fe4 = rows\("source_data/adsorption_proxy/fe4/fe4_adsorption_direction_audit_main_cliffs_v03\.csv"\)\n'
            r'for state in \("neutral", "protonated_lowest"\):\n'
            r'.*?'
            r'fe110 = rows\("source_data/adsorption_proxy/fe110_sentinel/fe110_sentinel_direction_audit_v03_fix01\.csv"\)',
            flags=re.DOTALL,
        )
        replacement = FE4_VALIDATION_BLOCK + '\nfe110 = rows("source_data/adsorption_proxy/fe110_sentinel/fe110_sentinel_direction_audit_v03_fix01.csv")'
        text, count = pattern.subn(replacement, text, count=1)
        require(count == 1, "Could not replace legacy Fe4 validation block")

    if "# BEGIN FE4 v1.0.1 master-evidence alignment" not in text:
        anchor = 'master = rows("source_data/master_evidence/master_evidence_table_v03c.csv")\n'
        require(anchor in text, "Could not find master-evidence validation anchor")
        text = text.replace(anchor, anchor + MASTER_VALIDATION_BLOCK + "\n", 1)

    require("== 6, f\"Fe4 {state}\"" not in text, "Legacy fixed Fe4 6/7 validator remains")
    require("# BEGIN FE4 v1.0.1 regression invariants" in text, "Missing Fe4 regression marker")
    require("# BEGIN FE4 v1.0.1 master-evidence alignment" in text, "Missing master alignment marker")
    return text


def patch_rebuilder(text: str) -> str:
    clean_block = '''    correction_note = (
        "# Fe4 direction-audit correction - v1.0.1\\n\\n"
        "The v1.0.0 Fe4 direction-audit table carried `observed_higher_IE = i` "
        "for every row instead of deriving the experimental winner from `IE_i` "
        "and `IE_j`. The Fe4 interaction energies and orientation selections were "
        "not changed.\\n\\n"
        "Corrected result in both neutral and lowest-energy protonated states: "
        "3/7 OK (0.4286); wrong pairs MC02, MC04, MC05 and MC12.\\n"
    )
    CORRECTION_NOTE.write_text(correction_note, encoding="utf-8")
'''
    pattern = re.compile(
        r'    CORRECTION_NOTE\.write_text\(\n.*?\n    \)\n',
        flags=re.DOTALL,
    )
    if pattern.search(text):
        text, count = pattern.subn(lambda _match: clean_block, text, count=1)
        require(count == 1, "Could not patch Fe4 rebuilder correction-note block")
    require('"# Fe4 direction-audit correction - v1.0.1\\n\\n"' in text, "Clean note writer not present")
    return text


def main(write: bool) -> None:
    validate_corrected_fe4()

    master_table_new = patch_master_table()
    master_summary_new = patch_master_summary()
    validator_old = VALIDATOR.read_text(encoding="utf-8")
    validator_new = patch_validator(validator_old)
    rebuilder_old = FE4_REBUILDER.read_text(encoding="utf-8")
    rebuilder_new = patch_rebuilder(rebuilder_old)

    changes = {
        MASTER_TABLE: MASTER_TABLE.read_text(encoding="utf-8-sig") != master_table_new,
        MASTER_SUMMARY: MASTER_SUMMARY.read_text(encoding="utf-8-sig") != master_summary_new,
        VALIDATOR: validator_old != validator_new,
        FE4_REBUILDER: rebuilder_old != rebuilder_new,
        CORRECTION_NOTE: CORRECTION_NOTE.read_text(encoding="utf-8", errors="replace") != CLEAN_NOTE,
    }

    print("FE4_MASTER_VALIDATION_ALIGNMENT_CHECK=PASS")
    print("master_rows_patched=MC04,MC05,MC12")
    print("master_fe4_calls=MC02/MC04/MC05/MC12 WRONG; MC06/MC07/MC08 OK")
    print("validation=raw IE and Eint derivation + summary/stability/master regression invariants")
    print("files_with_planned_changes=" + str(sum(changes.values())))

    if not write:
        for path, changed in changes.items():
            print(f"PLAN={'UPDATE' if changed else 'UNCHANGED'} {path.relative_to(ROOT).as_posix()}")
        print("MODE=CHECK_ONLY no files written")
        return

    MASTER_TABLE.write_text(master_table_new, encoding="utf-8")
    MASTER_SUMMARY.write_text(master_summary_new, encoding="utf-8")
    VALIDATOR.write_text(validator_new, encoding="utf-8")
    FE4_REBUILDER.write_text(rebuilder_new, encoding="utf-8")
    CORRECTION_NOTE.write_text(CLEAN_NOTE, encoding="utf-8")

    print("MODE=WRITE files updated")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="validate and preview without writing")
    mode.add_argument("--write", action="store_true", help="apply master-evidence and validation alignment")
    args = parser.parse_args()
    main(write=args.write)
