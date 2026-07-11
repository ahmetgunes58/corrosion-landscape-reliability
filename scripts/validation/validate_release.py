#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import csv
import hashlib
import io
import zipfile

ROOT = Path(__file__).resolve().parents[2]


def rows(rel: str):
    with (ROOT / rel).open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def near(a, b, tol=5e-4):
    return abs(float(a) - float(b)) <= tol


def require(condition, message):
    if not condition:
        raise AssertionError(message)


# ---------------------------------------------------------------------------
# Frozen scientific layer
# ---------------------------------------------------------------------------
pair = rows("source_data/active_registry/pair_registry_v03.csv")
require(len(pair) == 48, "pair registry row count")
require(len(pair[0]) == 34, "pair registry column count")
require(len({r["series_id"] for r in pair}) == 7, "series count")
compounds = {r["compound_i"] for r in pair} | {r["compound_j"] for r in pair}
require(len(compounds) == 27, "unique compound count")

matrix = rows("source_data/descriptor_audit/descriptor_direction_audit_matrix_all_pairs_v03.csv")
require(len(matrix) == 864, "descriptor call count")
summary = rows("source_data/descriptor_audit/descriptor_direction_audit_summary_v03.csv")
expected = {
    ("neutral", "E_HOMO_eV"): (28, 48),
    ("protonated_lowest", "E_HOMO_eV"): (30, 48),
    ("neutral", "E_LUMO_eV"): (23, 48),
    ("protonated_lowest", "E_LUMO_eV"): (23, 48),
    ("neutral", "homo_lumo_gap_eV"): (31, 48),
    ("protonated_lowest", "homo_lumo_gap_eV"): (31, 48),
    ("neutral", "dipole_D"): (26, 48),
    ("protonated_lowest", "dipole_D"): (32, 48),
    ("neutral", "hardness_eta_eV"): (31, 48),
    ("protonated_lowest", "hardness_eta_eV"): (31, 48),
    ("neutral", "softness_S_eV_inv"): (31, 48),
    ("protonated_lowest", "softness_S_eV_inv"): (31, 48),
    ("neutral", "electronegativity_chi_eV"): (27, 48),
    ("protonated_lowest", "electronegativity_chi_eV"): (26, 48),
    ("neutral", "electrophilicity_omega_eV"): (26, 48),
    ("protonated_lowest", "electrophilicity_omega_eV"): (28, 48),
    ("neutral", "deltaN_PhiFe4p82"): (21, 48),
    ("protonated_lowest", "deltaN_PhiFe4p82"): (20, 48),
}
for row in summary:
    key = (row["descriptor_state"], row["descriptor"])
    if row["scope"] == "all_48_pairs" and key in expected:
        ok, total = expected[key]
        require(
            int(row["n_OK"]) == ok and int(row["n_pairs_with_direction"]) == total,
            f"descriptor summary mismatch: {key}",
        )

mc02 = [r for r in pair if r["compound_i"] == "L3" and r["compound_j"] == "L6"][0]
require(near(mc02["dZ"], 2.095) and near(mc02["max_FP_Tanimoto"], 0.772), "MC02 pair values")
mc_rows = [r for r in matrix if r["compound_i"] == "L3" and r["compound_j"] == "L6"]
for state in ("neutral", "protonated_lowest"):
    state_rows = [r for r in mc_rows if r["descriptor_state"] == state]
    ok = {r["descriptor"] for r in state_rows if r["direction_OK_vs_IE"].lower() == "true"}
    wrong = {r["descriptor"] for r in state_rows if r["direction_OK_vs_IE"].lower() == "false"}
    require(ok == {"E_HOMO_eV", "electronegativity_chi_eV", "deltaN_PhiFe4p82"}, f"MC02 OK set {state}")
    require(
        wrong
        == {
            "E_LUMO_eV",
            "homo_lumo_gap_eV",
            "dipole_D",
            "hardness_eta_eV",
            "softness_S_eV_inv",
            "electrophilicity_omega_eV",
        },
        f"MC02 wrong set {state}",
    )

# BEGIN FE4 v1.0.1 regression invariants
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

fe110 = rows("source_data/adsorption_proxy/fe110_sentinel/fe110_sentinel_direction_audit_v03_fix01.csv")
require(len(fe110) == 6 and sum(r["direction_OK"].lower() == "true" for r in fe110) == 4, "Fe110 summary")
require({r["pair_id"] for r in fe110 if r["direction_OK"].lower() == "false"} == {"MC02", "MC07"}, "Fe110 wrong pairs")

dft = rows("source_data/dft_sentinel/dft_sentinel_direction_audit_r2scan3c_v03.csv")
mc_dft = [r for r in dft if r["pair_id"] == "MC02"][0]
require(near(mc_dft["L3_gap_eV"], 2.7936, 1e-6) and near(mc_dft["L6_gap_eV"], 1.6049, 1e-6), "MC02 DFT gap")
require(
    mc_dft["ok_gap_eV"].lower() == "false"
    and mc_dft["ok_homo_eV"].lower() == "true"
    and mc_dft["ok_lumo_eV"].lower() == "false",
    "MC02 DFT directions",
)

holm = rows("source_data/reliability_contrast/cliff_noncliff_fisher_holm_v04.csv")
require(len(holm) == 6, "Holm row count")
require([round(float(r["holm_p_adjusted"]), 3) for r in holm] == [0.542, 0.105, 0.316, 0.078, 0.542, 0.316], "Holm values")

master = rows("source_data/master_evidence/master_evidence_table_v03c.csv")
# BEGIN FE4 v1.0.1 master-evidence alignment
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

mc_master = [r for r in master if r["selection_id"] == "MC02"][0]
require(
    near(mc_master["perm_global_eligible_dZ_ge_1_obs"], 24)
    and near(mc_master["perm_fp_primary_obs"], 16)
    and near(mc_master["perm_UPAD_L6_obs"], 3),
    "permutation endpoints",
)

perm = rows("source_data/permutation_null/permutation_null_summary_v03.csv")
require(len(perm) == 5, "permutation summary row count")
perm_expected = {
    "eligible_dZ_ge_1_cliffs": (24, 25.004, 1.00000, -1.41),
    "tier1_strict_MMP_cliffs_dZ_ge_1": (17, 17.330, 0.82026, -0.38),
    "fp_primary_cliffs_maxFP_ge_0p80_dZ_ge_1": (16, 13.408, 0.02565, 2.18),
    "fp_strong_cliffs_maxFP_ge_0p85_dZ_ge_1p5": (5, 5.793, 0.82041, -0.56),
    "UPAD_L6_tier1_cliffs_dZ_ge_1": (3, 3.426, 1.00000, -0.86),
}
for row in perm:
    obs, mean, p_ge, z = perm_expected[row["endpoint"]]
    require(
        near(row["observed"], obs) and near(row["null_mean"], mean)
        and near(row["p_ge"], p_ge, 1e-5) and near(row["z"], z, 1e-2),
        f"permutation summary mismatch: {row['endpoint']}",
    )

# ---------------------------------------------------------------------------
# Standardized v13 figure layer
# ---------------------------------------------------------------------------
stems = [
    "Graphical_Abstract_final_v13",
    "Figure1_chemical_context_final_v13",
    "Figure2_workflow_final_v13",
    "Figure3_cliff_control_final_v13",
    "Figure4_series_landscape_final_v13",
    "Figure5_mc02_convergent_node_final_v13",
    "FigureS1_structure_atlas_final_v13",
]
for stem in stems:
    for ext, suffix in (("pdf", ""), ("svg", ""), ("png", "_600dpi")):
        name = f"{stem}{suffix}.{ext}"
        require((ROOT / "figures" / "output_final" / ext / name).is_file(), f"missing figure {name}")

manifest = rows("figures/provenance/figure_generation_manifest_v13.csv")
require(len(manifest) == 7, "v13 figure manifest row count")
require(all(r["qc_status"] == "FINAL_QC_PASS_V13" for r in manifest), "v13 figure QC status")
require((ROOT / "figures" / "provenance" / "Table_S22_figure_generation_provenance_v13.csv").is_file(), "missing Table S22 v13")
require((ROOT / "figures" / "provenance" / "CLR_figure_set_contact_sheet_v13.png").is_file(), "missing v13 contact sheet")

# Canonical scripts must not write to variant working directories.
for script_name in [
    "make_graphical_abstract.py",
    "make_fig1_chemical_context.py",
    "make_fig2_workflow.py",
    "make_fig3_cliff_control.py",
    "make_fig4_series_landscape.py",
    "make_fig5_mc02_node.py",
    "make_figS1_structure_atlas.py",
]:
    text = (ROOT / "figures" / "scripts" / script_name).read_text(encoding="utf-8")
    require("output_working" not in text and "svg_to_work_outputs" not in text and "WORK_OUT" not in text, f"non-standard output path in {script_name}")

# TIFF bundle is distributed as one GitHub-safe archive.
tiff_zip = ROOT / "figures" / "submission_tiff" / "CLR_JML_submission_figures_v13_tiff.zip"
require(tiff_zip.is_file(), "missing v13 TIFF bundle")
with zipfile.ZipFile(tiff_zip) as archive:
    names = set(archive.namelist())
    expected_tiffs = {f"{stem}_600dpi.tiff" for stem in stems}
    require(expected_tiffs.issubset(names), "TIFF bundle contents")
    require("SHA256_TIFF_FILES.txt" in names, "TIFF checksum file")
    checksum_lines = archive.read("SHA256_TIFF_FILES.txt").decode("utf-8").strip().splitlines()
    checksum_map = {line.split(maxsplit=1)[1]: line.split(maxsplit=1)[0] for line in checksum_lines}
    for name in expected_tiffs:
        require(hashlib.sha256(archive.read(name)).hexdigest() == checksum_map[name], f"TIFF checksum {name}")

# Public-release hygiene. Check the intended release set rather than ignored local build artefacts.
from release_file_policy import iter_release_files

for path in iter_release_files(ROOT):
    rel = path.relative_to(ROOT).as_posix()
    require("_v10" not in path.name, "legacy v10 asset present")
    require(path.name != "FIGURE_STRATEGY_LOCK_v03c.txt", "obsolete strategy lock present")
    require("output_working" not in rel, "working output present")

print("OVERALL=PASS")
print("series=7 compounds=27 pairs=48 descriptor_calls=864")
print("figure_layer=v13 standardized outputs; 7 canonical scripts; 28 generated formats locally")
print("MC02=xTB 3/9 OK in both states; Fe4 wrong in both; Fe110 wrong; r2SCAN gap/LUMO wrong and HOMO OK")
print("Holm_adjusted=0.542,0.105,0.316,0.078,0.542,0.316")
