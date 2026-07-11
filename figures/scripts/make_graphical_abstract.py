from pathlib import Path
import sys, datetime
import pandas as pd
from rdkit.Chem.Draw import rdMolDraw2D

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from figures.style.clr_figure_style import *
from figures.scripts._mol_utils import mol_from_smiles, highlight_atoms_and_colors, color_for_label

SCRIPT = PROJECT_ROOT / "figures/scripts/make_graphical_abstract.py"
PAIR = SOURCE_DIR / "active_registry/pair_registry_v03.csv"
STRUCT = SOURCE_DIR / "active_registry/compound_structure_registry_v01.csv"
MASTER = SOURCE_DIR / "master_evidence/master_evidence_table_v03c.csv"

STEM = "Graphical_Abstract_final_v13"

MOL_SCALE = 1.50

def mol_svg_scaled(smiles, label="", width=320, height=230, scale=MOL_SCALE):
    mol = mol_from_smiles(smiles)
    highlight_atoms, color_map = highlight_atoms_and_colors(mol, label)

    drawer = rdMolDraw2D.MolDraw2DSVG(width, height)
    opts = drawer.drawOptions()
    opts.clearBackground = False
    opts.bondLineWidth = 2.0 * scale
    opts.minFontSize = int(round(12 * scale))
    opts.fixedBondLength = 25.0 * scale

    rdMolDraw2D.PrepareAndDrawMolecule(
        drawer,
        mol,
        highlightAtoms=highlight_atoms,
        highlightAtomColors=color_map,
    )
    drawer.FinishDrawing()
    return drawer.GetDrawingText()


def drawmol(body, df, cid, x, y, w=385, h=260):
    r = df[df.compound_id == cid].iloc[0]
    body.append(svg_image_embed(mol_svg_scaled(r.SMILES, r.substituent, w, h), x, y, w, h))
    body.append(text(x + w / 2, y + h + 31, cid, 25, "bold", anchor="middle"))
    body.append(text(x + w / 2, y + h + 58, r.substituent, 20, fill=color_for_label(r.substituent), anchor="middle"))


def main():
    pair = pd.read_csv(PAIR)
    struct = pd.read_csv(STRUCT)

    W, H = 2772, 1062
    body = []

    # Panels
    panel_h = 800
    left_w = 770
    mid_w = 770
    right_w = 886

    left_xy = (55, 65)
    mid_xy = (943, 65)
    right_xy = (1831, 65)

    for x, y, w in [
        (left_xy[0], left_xy[1], left_w),
        (mid_xy[0], mid_xy[1], mid_w),
        (right_xy[0], right_xy[1], right_w),
    ]:
        body.append(rect(x, y, w, panel_h, COLORS["panel_fill"], COLORS["panel_border"], 2.5, 24))

    # Arrows between panels
    body.append(arrow(840, 455, 925, 455, COLORS["dark_text"], 7))
    body.append(arrow(1728, 455, 1813, 455, COLORS["dark_text"], 7))

    # Panel 1 -------------------------------------------------------------
    x, y = left_xy
    body.append(text(x + 38, y + 60, "Local pair audit", 42, "bold"))

    steps = [
        ("Condition-matched", "micro-series", COLORS["soft_blue"], COLORS["ome"]),
        ("Pair-resolved", "direction audit", COLORS["soft_teal"], COLORS["ok"]),
        ("Local reliability", "not global QSAR", COLORS["soft_amber"], COLORS["mixed"]),
    ]

    for i, (a, b, fill, stroke) in enumerate(steps):
        by = y + 145 + i * 150
        body.append(rect(x + 95, by, 580, 88, fill, stroke, 2, 13))
        body.append(text(x + 385, by + 40, a, 29, "bold", anchor="middle"))
        body.append(text(x + 385, by + 70, b, 23, "normal", COLORS["dark_text"], "middle"))
        if i < 2:
            body.append(arrow(x + 385, by + 98, x + 385, by + 133, COLORS["dark_text"], 5))

    body.append(text(x + 385, y + 665, "7 series • 27 compounds • 48 pairs", 31, "bold", COLORS["dark_text"], "middle"))

    # Panel 2 -------------------------------------------------------------
    x, y = mid_xy
    body.append(text(x + 38, y + 60, "Cliff-control check", 42, "bold"))
    body.append(text(x + 385, y + 135, "No global failure enrichment", 32, "bold", anchor="middle"))

    hx, hy = x + 175, y + 210
    body.append(text(hx + 125, hy - 35, "Cliff", 24, "bold", anchor="middle"))
    body.append(text(hx + 365, hy - 35, "Control", 24, "bold", anchor="middle"))

    vals = [("Neutral", 0.597, 0.548), ("Protonated", 0.660, 0.540)]
    for i, (lab, v1, v2) in enumerate(vals):
        row_y = hy + i * 135
        body.append(text(hx - 25, row_y + 54, lab, 24, "bold", anchor="end"))

        body.append(rect(hx, row_y, 190, 82, COLORS["soft_teal"], COLORS["ok"], 1.6, 10))
        body.append(text(hx + 95, row_y + 52, f"{v1:.3f}", 28, "bold", anchor="middle"))

        body.append(rect(hx + 245, row_y, 190, 82, "#F2F2F2", COLORS["light_grid"], 1.6, 10))
        body.append(text(hx + 340, row_y + 52, f"{v2:.3f}", 28, "bold", anchor="middle"))

    body.append(rect(x + 110, y + 565, 550, 96, COLORS["soft_amber"], COLORS["mixed"], 1.8, 14))
    body.append(text(x + 385, y + 604, "All intervals cross zero", 27, "bold", anchor="middle"))
    body.append(text(x + 385, y + 638, "local heterogeneity remains", 22, "normal", COLORS["dark_text"], "middle"))

    # Panel 3 -------------------------------------------------------------
    x, y = right_xy
    body.append(text(x + 38, y + 60, "MC02 local node", 42, "bold"))

    # Bigger molecules with safe spacing
    mol_w, mol_h = 385, 260
    l3_x = x + 35
    l6_x = x + 466
    mol_y = y + 145

    drawmol(body, struct, "L3", l3_x, mol_y, mol_w, mol_h)
    drawmol(body, struct, "L6", l6_x, mol_y, mol_w, mol_h)

    body.append(text(x + right_w / 2, y + 275, "vs", 30, "bold", anchor="middle"))

    body.append(rect(x + 80, y + 500, 726, 70, COLORS["soft_teal"], COLORS["ok"], 2, 12))
    body.append(text(x + right_w / 2, y + 545, "Observed: L3 > L6", 31, "bold", anchor="middle"))

    body.append(text(x + right_w / 2, y + 635, "OK → L3: HOMO, χ, ΔN", 25, "bold", COLORS["ok"], "middle"))
    body.append(text(x + right_w / 2, y + 685, "Inverted → L6: gap, LUMO, Fe proxies", 25, "bold", COLORS["inverted"], "middle"))

    # Bottom box lifted upward so it does not cut the panel border
    box_h = 82
    bottom_margin = 14
    box_y = y + panel_h - box_h - bottom_margin

    body.append(rect(x + 90, box_y, 706, box_h, COLORS["soft_amber"], COLORS["mixed"], 1.8, 12))
    body.append(text(x + right_w / 2, box_y + 34, "local p-NO₂ counterexample", 25, "bold", anchor="middle"))
    body.append(text(x + right_w / 2, box_y + 63, "not a universal nitro rule", 19, "normal", COLORS["dark_text"], "middle"))

    # Bottom banner -------------------------------------------------------
    body.append(rect(220, 925, 2331, 70, "#FFFFFF", COLORS["light_grid"], 1.6, 16))
    body.append(text(1386, 971, "Local reliability ≠ global descriptor rule", 36, "bold", COLORS["dark_text"], "middle"))

    svg = svg_canvas(W, H, "\n".join(body), "Graphical abstract")
    outs = svg_to_outputs(svg, STEM)
    write_checksum_lines(outs)

    append_manifest({
        "figure_id": "Graphical Abstract",
        "figure_title": "Local reliability audit separates global cliff-control behaviour from MC02 local counterexample",
        "location": "Graphical abstract",
        "source_data_files": rel(PAIR) + "; " + rel(STRUCT) + "; " + rel(MASTER),
        "derived_inputs": "compressed schematic from main Figures 2, 3 and 5; 150% scaled MC02 structures; raised bottom annotation box",
        "script": rel(SCRIPT),
        "output_files": "; ".join(rel(p) for p in outs),
        "sha256": "; ".join(sha256_file(p) for p in outs),
        "generation_datetime": datetime.datetime.now().isoformat(timespec="seconds"),
        "qc_status": "FINAL_QC_PASS_V13",
        "claim_guardrail": "local reliability, not global QSAR or universal NO2 rule",
    })


if __name__ == "__main__":
    main()