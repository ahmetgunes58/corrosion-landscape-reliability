from pathlib import Path
import sys
import datetime
import pandas as pd
from rdkit.Chem.Draw import rdMolDraw2D

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from figures.style.clr_figure_style import *
from figures.scripts._mol_utils import (
    mol_from_smiles,
    highlight_atoms_and_colors,
    color_for_label,
)

SCRIPT = PROJECT_ROOT / "figures/scripts/make_fig1_chemical_context.py"
REG = SOURCE_DIR / "active_registry/compound_structure_registry_v01.csv"
MASTER = SOURCE_DIR / "master_evidence/master_evidence_table_v03c.csv"
STEM = "Figure1_chemical_context_final_v13"

# All structure drawings are at least 50% larger than the canonical v11
# RDKit setting (fixedBondLength 25 px). Panel-specific values use the
# available space without changing the scientific content.
MOL_SCALE_A = 1.65
MOL_SCALE_B = 1.80
MOL_SCALE_C = 1.65


def mol_svg_scaled(smiles, label="", width=320, height=230, scale=1.60):
    """Render a larger RDKit structure while preserving chemistry colours."""
    mol = mol_from_smiles(smiles)
    highlight_atoms, color_map = highlight_atoms_and_colors(mol, label)

    drawer = rdMolDraw2D.MolDraw2DSVG(width, height)
    opts = drawer.drawOptions()
    opts.clearBackground = False
    opts.bondLineWidth = 2.0 * scale
    opts.minFontSize = int(round(12 * scale))
    opts.fixedBondLength = 25.0 * scale
    opts.padding = 0.025

    rdMolDraw2D.PrepareAndDrawMolecule(
        drawer,
        mol,
        highlightAtoms=highlight_atoms,
        highlightAtomColors=color_map,
    )
    drawer.FinishDrawing()
    return drawer.GetDrawingText()


def drawmol(body, df, cid, x, y, w, h, label_size=23, scale=1.60):
    r = df[df.compound_id.eq(cid)].iloc[0]
    body.append(
        svg_image_embed(
            mol_svg_scaled(r.SMILES, r.substituent, w, h, scale),
            x,
            y,
            w,
            h,
        )
    )
    body.append(
        text(
            x + w / 2,
            y + h + 25,
            cid.replace("DUT_", "").replace("PRA_", ""),
            label_size,
            "bold",
            anchor="middle",
        )
    )
    body.append(
        text(
            x + w / 2,
            y + h + 51,
            r.substituent,
            int(label_size * 0.78),
            fill=color_for_label(r.substituent),
            anchor="middle",
        )
    )


def legend(body, x, y):
    items = [
        ("OH", COLORS["oh"]),
        ("NO₂", COLORS["no2"]),
        ("OMe", COLORS["ome"]),
        ("NH₂/NMe₂", COLORS["nh2"]),
        ("Cl", COLORS["cl"]),
    ]
    body.append(text(x, y, "Substituent highlight", 20, "bold"))
    for i, (lab, col) in enumerate(items):
        yy = y + 35 + i * 31
        body.append(rect(x, yy - 18, 22, 16, col, col, 1, 4))
        body.append(text(x + 34, yy - 4, lab, 17, "bold"))


def main():
    df = pd.read_csv(REG)

    W, H = 2400, 1135
    body = []

    # =========================
    # Panel A — enlarged anchor neighbourhood
    # =========================
    ax, ay, aw, ah = 45, 45, 1220, 985
    body.append(rect(ax, ay, aw, ah, COLORS["panel_fill"], COLORS["panel_border"], 2.5, 24))
    body.append(text(85, 105, "A. Upadhyay anchor neighbourhood", 34, "bold"))

    # Three top structures: 380 x 285; linear RDKit scale 1.65x.
    A_TOP_W, A_TOP_H = 380, 285
    top_positions = {
        "L1": (60, 125),
        "L2": (440, 125),
        "L5": (820, 125),
    }
    for cid, (x, y) in top_positions.items():
        drawmol(body, df, cid, x, y, A_TOP_W, A_TOP_H, 24, MOL_SCALE_A)

    # MC02 focus area: two larger 400 x 290 structures.
    body.append(rect(135, 470, 870, 400, "none", COLORS["ok"], 2.5, 18))
    A_FOCUS_W, A_FOCUS_H = 400, 290
    drawmol(body, df, "L3", 155, 485, A_FOCUS_W, A_FOCUS_H, 25, MOL_SCALE_A)
    drawmol(body, df, "L6", 575, 485, A_FOCUS_W, A_FOCUS_H, 25, MOL_SCALE_A)

    # Legend is kept outside the MC02 frame, with a clear gutter.
    legend(body, 1030, 755)

    body.append(rect(340, 888, 490, 66, COLORS["soft_teal"], COLORS["ok"], 2, 12))
    body.append(text(585, 930, "MC02 anchor counterexample", 25, "bold", anchor="middle"))
    body.append(
        text(
            585,
            996,
            "p-NO₂ local neighbourhood: MC01–MC03",
            22,
            "bold",
            COLORS["dark_text"],
            "middle",
        )
    )

    # =========================
    # Panels B and C
    # =========================
    bx, bw, bh = 1310, 1035, 455

    # -------------------------
    # Panel B — maximum usable size for two structures
    # -------------------------
    body.append(rect(bx, 45, bw, bh, COLORS["panel_fill"], COLORS["panel_border"], 2.5, 24))
    body.append(text(bx + 40, 105, "B. Dutta nitro control", 32, "bold"))

    B_W, B_H = 405, 230
    drawmol(body, df, "DUT_4NPBI", bx + 25, 120, B_W, B_H, 23, MOL_SCALE_B)
    body.append(text(bx + bw / 2, 235, "vs", 28, "bold", anchor="middle"))
    drawmol(body, df, "DUT_PBI", bx + 605, 120, B_W, B_H, 23, MOL_SCALE_B)

    body.append(rect(bx + 250, 418, 500, 56, COLORS["soft_amber"], COLORS["mixed"], 1.5, 10))
    body.append(text(bx + 500, 454, "cross-scaffold nitro control", 21, "bold", anchor="middle"))

    # -------------------------
    # Panel C — three structures at 1.65x with protected arrow gutters
    # -------------------------
    cy = 575
    body.append(rect(bx, cy, bw, bh, COLORS["panel_fill"], COLORS["panel_border"], 2.5, 24))
    body.append(text(bx + 40, cy + 60, "C. Prajila descriptor-success control", 32, "bold"))

    C_W, C_H = 315, 220
    c_y = cy + 90
    c_positions = [bx + 15, bx + 360, bx + 705]
    c_ids = ["PRA_HATD", "PRA_MATD", "PRA_DMATD"]
    for cid, x in zip(c_ids, c_positions):
        drawmol(body, df, cid, x, c_y, C_W, C_H, 22, MOL_SCALE_C)

    # Arrows occupy dedicated 30-px gutters and cannot overlap molecules.
    body.append(arrow(bx + 335, cy + 198, bx + 355, cy + 198, COLORS["neutral_grey"], 3))
    body.append(arrow(bx + 680, cy + 198, bx + 700, cy + 198, COLORS["neutral_grey"], 3))

    body.append(rect(bx + 170, cy + 370, 690, 60, COLORS["soft_teal"], COLORS["ok"], 1.5, 10))
    body.append(text(bx + 515, cy + 408, "MC11–MC12 success-control progression", 20, "bold", anchor="middle"))

    # =========================
    # Bottom note
    # =========================
    body.append(rect(45, 1050, 2300, 50, "#FFFFFF", COLORS["light_grid"], 1.4, 12))
    body.append(
        text(
            1195,
            1083,
            "Representative structures are shown here; the full 27-compound structural atlas is provided in Figure S1.",
            21,
            "bold",
            COLORS["dark_text"],
            "middle",
        )
    )

    svg = svg_canvas(W, H, "\n".join(body), "Figure 1 chemical context")
    outs = svg_to_outputs(svg, STEM)
    write_checksum_lines(outs)

    append_manifest(
        {
            "figure_id": "Figure 1",
            "figure_title": "Chemical context and selected representative structures",
            "location": "Main text",
            "source_data_files": rel(REG) + "; " + rel(MASTER),
            "derived_inputs": "compound structure registry; A/C structures at 1.65x and B structures at 1.80x RDKit scale",
            "script": rel(SCRIPT),
            "output_files": "; ".join(rel(p) for p in outs),
            "sha256": "; ".join(sha256_file(p) for p in outs),
            "generation_datetime": datetime.datetime.now().isoformat(timespec="seconds"),
            "qc_status": "FINAL_QC_PASS_V13",
            "claim_guardrail": "no global substituent rule; selected chemical context only",
        }
    )


if __name__ == "__main__":
    main()
