#!/usr/bin/env python3
"""Rebuild the Fe4 direction-audit layer for CLR v1.0.1.

This correction derives the experimental winner from IE_i/IE_j for each
selected pair, rather than trusting the historical observed_higher_IE field.
The Fe4-predicted winner is derived from the more negative interaction energy.

Usage from the repository root:
    python -B scripts/corrections/rebuild_fe4_direction_audit_v1_0_1.py --check
    python -B scripts/corrections/rebuild_fe4_direction_audit_v1_0_1.py --write
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[2]
FE4_DIR = ROOT / "source_data" / "adsorption_proxy" / "fe4"

SELECTION_FILE = ROOT / "source_data" / "cliff_selection" / "main_cliff_selection_v03.csv"
PAIR_FILE = ROOT / "source_data" / "active_registry" / "pair_registry_v03.csv"
BEST_FILE = FE4_DIR / "fe4_adsorption_proxy_best_orientation_v03.csv"

AUDIT_FILE = FE4_DIR / "fe4_adsorption_direction_audit_main_cliffs_v03.csv"
INTERPRETED_FILE = FE4_DIR / "fe4_direction_main_cliffs_interpreted_v03.csv"
SUMMARY_FILE = FE4_DIR / "fe4_adsorption_direction_summary_v03.csv"
STABILITY_FILE = FE4_DIR / "fe4_pair_level_stability_summary_v03.csv"
NEXT_ACTION_FILE = FE4_DIR / "fe4_next_action_decision_v03.csv"
CORRECTION_NOTE = FE4_DIR / "FE4_DIRECTION_CORRECTION_v1.0.1.md"

AUDITED_IDS = ("MC02", "MC04", "MC05", "MC06", "MC07", "MC08", "MC12")
STATES = ("neutral", "protonated_lowest")
EXPECTED_WRONG = {"MC02", "MC04", "MC05", "MC12"}

AUDIT_FIELDS = [
    "selection_id", "series_id", "compound_i", "compound_j", "dIE", "dZ",
    "mmp_tier", "state", "Eint_i_eV", "Eint_j_eV",
    "delta_Eint_j_minus_i_eV", "observed_higher_IE",
    "predicted_higher_by_Fe4_proxy", "direction_OK_vs_IE", "orientation_i",
    "orientation_j", "status", "direction_rule",
]

INTERPRETED_FIELDS = [
    "selection_id", "series_id", "compound_i", "compound_j", "state",
    "Eint_i_eV", "Eint_j_eV", "observed_higher_IE",
    "predicted_higher_by_Fe4_proxy", "direction_OK_vs_IE", "orientation_i",
    "orientation_j",
]


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def write_rows(path: Path, fieldnames: list[str], rows: Iterable[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def as_float(value: str, label: str) -> float:
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Non-numeric {label}: {value!r}") from exc
    if not math.isfinite(result):
        raise ValueError(f"Non-finite {label}: {value!r}")
    return result


def pair_key(series_id: str, compound_i: str, compound_j: str) -> tuple[str, str, str]:
    return series_id, compound_i, compound_j


def main(write: bool) -> None:
    selections = {row["selection_id"]: row for row in read_rows(SELECTION_FILE)}
    pairs = {
        pair_key(row["series_id"], row["compound_i"], row["compound_j"]): row
        for row in read_rows(PAIR_FILE)
    }
    best = {
        (row["compound_id"], row["state"]): row
        for row in read_rows(BEST_FILE)
    }

    missing_ids = [sid for sid in AUDITED_IDS if sid not in selections]
    if missing_ids:
        raise AssertionError(f"Missing selected pair IDs: {missing_ids}")

    audit_rows: list[dict[str, object]] = []
    for sid in AUDITED_IDS:
        sel = selections[sid]
        pkey = pair_key(sel["series_id"], sel["compound_i"], sel["compound_j"])
        if pkey not in pairs:
            raise AssertionError(f"Pair registry row not found for {sid}: {pkey}")
        pair = pairs[pkey]

        ie_i = as_float(pair["IE_i"], f"{sid} IE_i")
        ie_j = as_float(pair["IE_j"], f"{sid} IE_j")
        if math.isclose(ie_i, ie_j, rel_tol=0.0, abs_tol=1e-12):
            raise AssertionError(f"IE tie is unsupported for {sid}")
        observed = "i" if ie_i > ie_j else "j"

        for state in STATES:
            try:
                row_i = best[(sel["compound_i"], state)]
                row_j = best[(sel["compound_j"], state)]
            except KeyError as exc:
                raise AssertionError(f"Missing Fe4 best-orientation row for {sid}, {state}: {exc}") from exc

            eint_i = as_float(row_i["Eint_Fe4_proxy_eV"], f"{sid} {state} Eint_i")
            eint_j = as_float(row_j["Eint_Fe4_proxy_eV"], f"{sid} {state} Eint_j")
            if math.isclose(eint_i, eint_j, rel_tol=0.0, abs_tol=1e-12):
                raise AssertionError(f"Fe4 Eint tie is unsupported for {sid}, {state}")
            predicted = "i" if eint_i < eint_j else "j"  # more negative is favoured
            ok = observed == predicted

            audit_rows.append(
                {
                    "selection_id": sid,
                    "series_id": sel["series_id"],
                    "compound_i": sel["compound_i"],
                    "compound_j": sel["compound_j"],
                    "dIE": sel["dIE"],
                    "dZ": sel["dZ"],
                    "mmp_tier": sel["mmp_tier"],
                    "state": state,
                    "Eint_i_eV": row_i["Eint_Fe4_proxy_eV"],
                    "Eint_j_eV": row_j["Eint_Fe4_proxy_eV"],
                    "delta_Eint_j_minus_i_eV": repr(eint_j - eint_i),
                    "observed_higher_IE": observed,
                    "predicted_higher_by_Fe4_proxy": predicted,
                    "direction_OK_vs_IE": ok,
                    "orientation_i": row_i["orientation"],
                    "orientation_j": row_j["orientation"],
                    "status": "PASS",
                    "direction_rule": "more_negative_Eint_Fe4_proxy_eV predicts higher IE",
                }
            )

    # Regression invariants: both states must yield the same 3/7 split.
    for state in STATES:
        state_rows = [row for row in audit_rows if row["state"] == state]
        wrong = {str(row["selection_id"]) for row in state_rows if not bool(row["direction_OK_vs_IE"])}
        n_ok = sum(bool(row["direction_OK_vs_IE"]) for row in state_rows)
        if len(state_rows) != 7 or n_ok != 3 or wrong != EXPECTED_WRONG:
            raise AssertionError(
                f"Unexpected corrected Fe4 result for {state}: n={len(state_rows)}, "
                f"n_OK={n_ok}, wrong={sorted(wrong)}"
            )

    interpreted_rows = [{key: row[key] for key in INTERPRETED_FIELDS} for row in audit_rows]

    summary_rows: list[dict[str, object]] = []
    for state in STATES:
        state_rows = [row for row in audit_rows if row["state"] == state]
        n_ok = sum(bool(row["direction_OK_vs_IE"]) for row in state_rows)
        summary_rows.append(
            {
                "state": state,
                "n_pairs": len(state_rows),
                "n_OK": n_ok,
                "n_WRONG": len(state_rows) - n_ok,
                "OK_rate": f"{n_ok / len(state_rows):.4f}",
            }
        )

    stability_rows: list[dict[str, object]] = []
    for sid in AUDITED_IDS:
        pair_rows = [row for row in audit_rows if row["selection_id"] == sid]
        n_ok = sum(bool(row["direction_OK_vs_IE"]) for row in pair_rows)
        n_wrong = len(pair_rows) - n_ok
        if n_ok == len(pair_rows):
            interpretation = "Fe4_proxy_direction_stable_OK"
        elif n_wrong == len(pair_rows):
            interpretation = "Fe4_proxy_direction_stable_WRONG"
        else:
            interpretation = "Fe4_proxy_direction_state_sensitive_mixed"
        first = pair_rows[0]
        stability_rows.append(
            {
                "selection_id": sid,
                "series_id": first["series_id"],
                "compound_i": first["compound_i"],
                "compound_j": first["compound_j"],
                "n_states": len(pair_rows),
                "n_OK": n_ok,
                "n_WRONG": n_wrong,
                "interpretation": interpretation,
            }
        )

    next_action_rows = read_rows(NEXT_ACTION_FILE)
    patched = False
    for row in next_action_rows:
        if row.get("priority") == "A" and row.get("action", "").startswith("Lock Fe4 proxy"):
            row["reason"] = (
                "40/40 Fe4 complex runs parsed; corrected IE-derived direction audit gives "
                "3/7 main pairs OK in both neutral and protonated states; MC02, MC04, MC05 "
                "and MC12 are wrong. The proxy is retained as a directional model-sensitivity "
                "stress test, not as an accuracy benchmark."
            )
            patched = True
    if not patched:
        raise AssertionError("Could not locate the Fe4 lock row in fe4_next_action_decision_v03.csv")

    print("FE4_CORRECTION_CHECK=PASS")
    for row in summary_rows:
        print(
            f"state={row['state']} n_pairs={row['n_pairs']} n_OK={row['n_OK']} "
            f"n_WRONG={row['n_WRONG']} OK_rate={row['OK_rate']}"
        )
    print("wrong_pairs=MC02,MC04,MC05,MC12")

    if not write:
        print("MODE=CHECK_ONLY no files written")
        return

    write_rows(AUDIT_FILE, AUDIT_FIELDS, audit_rows)
    write_rows(INTERPRETED_FILE, INTERPRETED_FIELDS, interpreted_rows)
    write_rows(SUMMARY_FILE, ["state", "n_pairs", "n_OK", "n_WRONG", "OK_rate"], summary_rows)
    write_rows(
        STABILITY_FILE,
        ["selection_id", "series_id", "compound_i", "compound_j", "n_states", "n_OK", "n_WRONG", "interpretation"],
        stability_rows,
    )
    write_rows(NEXT_ACTION_FILE, ["priority", "action", "reason"], next_action_rows)

    correction_note = (
        "# Fe4 direction-audit correction - v1.0.1\n\n"
        "The v1.0.0 Fe4 direction-audit table carried `observed_higher_IE = i` "
        "for every row instead of deriving the experimental winner from `IE_i` "
        "and `IE_j`. The Fe4 interaction energies and orientation selections were "
        "not changed.\n\n"
        "Corrected result in both neutral and lowest-energy protonated states: "
        "3/7 OK (0.4286); wrong pairs MC02, MC04, MC05 and MC12.\n"
    )
    CORRECTION_NOTE.write_text(correction_note, encoding="utf-8")
    print("MODE=WRITE files updated")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="derive and validate without writing")
    mode.add_argument("--write", action="store_true", help="derive, validate and write corrected files")
    args = parser.parse_args()
    main(write=args.write)
