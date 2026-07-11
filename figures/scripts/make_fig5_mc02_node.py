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

SCRIPT = PROJECT_ROOT / "figures/scripts/make_fig5_mc02_node.py"
REG = SOURCE_DIR / "active_registry/compound_structure_registry_v01.csv"
MASTER = SOURCE_DIR / "master_evidence/master_evidence_table_v03c.csv"
DFT = SOURCE_DIR / "dft_sentinel/dft_sentinel_direction_audit_r2scan3c_v03.csv"
FE4 = SOURCE_DIR / "adsorption_proxy/fe4/fe4_adsorption_direction_audit_main_cliffs_v03.csv"
FE110 = (
    SOURCE_DIR
    / "adsorption_proxy/fe110_sentinel/fe110_sentinel_direction_audit_v03_fix01.csv"
)

STEM = "Figure5_mc02_convergent_node_final_v13"
MOL_SCALE = 1.65


def mol_svg_scaled(smiles, label="", width=430, height=315, scale=MOL_SCALE):
    """Draw the Figure 5 molecules at 165% of the canonical RDKit scale."""
    mol = mol_from_smiles(smiles)
    highlight_atoms, color_map = highlight_atoms_and_colors(mol, label)

    drawer = rdMolDraw2D.MolDraw2DSVG(width, height)
    options = drawer.drawOptions()
    options.clearBackground = False
    options.bondLineWidth = 2.0 * scale
    options.minFontSize = int(round(12 * scale))
    options.fixedBondLength = 25.0 * scale

    rdMolDraw2D.PrepareAndDrawMolecule(
        drawer,
        mol,
        highlightAtoms=highlight_atoms,
        highlightAtomColors=color_map,
    )
    drawer.FinishDrawing()
    return drawer.GetDrawingText()


def drawmol(body, df, cid, x, y, w=430, h=315):
    row = df[df.compound_id.eq(cid)].iloc[0]
    molecule = mol_svg_scaled(row.SMILES, row.substituent, w, h)
    body.append(svg_image_embed(molecule, x, y, w, h))
    body.append(text(x + w / 2, y + h + 30, cid, 30, "bold", anchor="middle"))
    body.append(
        text(
            x + w / 2,
            y + h + 64,
            row.substituent,
            24,
            fill=color_for_label(row.substituent),
            anchor="middle",
        )
    )


def box(body, x, y, w, h, label, fill, stroke=None, size=24, fill_text=None):
    body.append(rect(x, y, w, h, fill, stroke or fill, 2, 10))
    body.append(
        text(
            x + w / 2,
            y + h * 0.64,
            label,
            size,
            "bold",
            fill_text or COLORS["dark_text"],
            anchor="middle",
        )
    )


ENERGY_TOP = 800
ENERGY_BOTTOM = 975


def energy_y(e, emin=-5.6, emax=-1.6):
    return ENERGY_BOTTOM - (float(e) - emin) / (emax - emin) * (
        ENERGY_BOTTOM - ENERGY_TOP
    )


def energy_panel(
    body,
    xc,
    title_y,
    cid,
    homo,
    lumo,
    gap,
    hcol,
    lcol,
    gap_label_x,
):
    """Draw one orbital pair using dedicated, non-overlapping label zones."""
    bar_half = 120
    bracket_x = xc + 145
    yh = energy_y(homo)
    yl = energy_y(lumo)

    # Compound heading remains clearly above the LUMO label.
    body.append(text(xc, title_y, cid, 25, "bold", anchor="middle"))

    # Orbital bars.
    body.append(line(xc - bar_half, yh, xc + bar_half, yh, hcol, 10))
    body.append(line(xc - bar_half, yl, xc + bar_half, yl, lcol, 10))

    # Gap bracket.
    body.append(line(bracket_x, yh, bracket_x, yl, COLORS["neutral_grey"], 3.0))
    body.append(
        line(
            bracket_x - 10,
            yh,
            bracket_x + 10,
            yh,
            COLORS["neutral_grey"],
            3.0,
        )
    )
    body.append(
        line(
            bracket_x - 10,
            yl,
            bracket_x + 10,
            yl,
            COLORS["neutral_grey"],
            3.0,
        )
    )

    # Orbital labels are centered above their own bars.
    body.append(text(xc, yl - 14, f"LUMO {lumo:.4f}", 16, anchor="middle"))
    body.append(text(xc, yh - 14, f"HOMO {homo:.4f}", 16, anchor="middle"))

    # Gap text has its own right-hand zone and cannot collide with the bars.
    gap_y = (yh + yl) / 2 + 5
    body.append(
        text(
            gap_label_x,
            gap_y,
            f"gap {gap:.4f} eV",
            17,
            "bold",
            anchor="start",
        )
    )


def main():
    df = pd.read_csv(REG)
    master = pd.read_csv(MASTER)
    mc02 = master[master.selection_id.eq("MC02")].iloc[0]

    body = []
    W, H = 2900, 1220

    # ------------------------------------------------------------------
    # A. MC02 structures and observed direction
    # ------------------------------------------------------------------
    body.append(
        rect(45, 45, 960, 1110, COLORS["panel_fill"], COLORS["panel_border"], 2.5, 22)
    )
    body.append(text(85, 108, "A. MC02 structures and observed direction", 34, "bold"))

    # 165% RDKit scale, with 50 px separation and safe panel margins.
    drawmol(body, df, "L3", 70, 160, 430, 315)
    drawmol(body, df, "L6", 550, 160, 430, 315)
    body.append(text(525, 338, "vs", 30, "bold", anchor="middle"))

    box(
        body,
        130,
        612,
        830,
        68,
        "Observed: L3 > L6",
        COLORS["soft_teal"],
        COLORS["ok"],
        33,
    )

    body.append(rect(130, 720, 830, 215, COLORS["white"], COLORS["light_grid"], 2, 14))
    body.append(text(175, 765, f"IE(L3) = {float(mc02.IE_i):.4f}", 27, "bold"))
    body.append(text(585, 765, f"IE(L6) = {float(mc02.IE_j):.4f}", 27, "bold"))
    body.append(text(175, 823, f"ΔZ = {float(mc02.dZ):.3f}", 31, "bold", COLORS["ok"]))
    body.append(
        text(
            585,
            823,
            f"maxFP = {float(mc02.max_FP_Tanimoto):.3f}",
            31,
            "bold",
            COLORS["dark_text"],
        )
    )
    body.append(badge(175, 872, "strict-MMP high contrast", COLORS["soft_blue"], COLORS["ome"], 23))
    body.append(badge(585, 872, "not primary FP cliff", COLORS["soft_amber"], COLORS["mixed"], 23))

    body.append(rect(130, 978, 830, 82, COLORS["white"], COLORS["light_grid"], 2, 12))
    body.append(
        text(
            545,
            1018,
            "local pair-level anchor; not a global substituent rule",
            25,
            "bold",
            COLORS["neutral_grey"],
            "middle",
        )
    )

    # ------------------------------------------------------------------
    # B. Descriptor direction split
    # ------------------------------------------------------------------
    body.append(
        rect(1030, 45, 655, 1110, COLORS["panel_fill"], COLORS["panel_border"], 2.5, 22)
    )
    body.append(text(1070, 108, "B. Descriptor direction split", 34, "bold"))

    box(body, 1092, 190, 532, 66, "Correct → L3", COLORS["soft_teal"], COLORS["ok"], 30)
    for i, label in enumerate(["HOMO", "χ", "ΔN"]):
        box(
            body,
            1130 + i * 166,
            295,
            126,
            74,
            label,
            COLORS["ok"],
            COLORS["ok"],
            29,
            fill_text=COLORS["white"],
        )

    box(body, 1092, 455, 532, 66, "Inverted → L6", COLORS["soft_red"], COLORS["inverted"], 30)
    for i, label in enumerate(["gap", "LUMO", "dipole", "η", "S", "ω"]):
        box(
            body,
            1130 + (i % 3) * 166,
            565 + (i // 3) * 105,
            126,
            74,
            label,
            COLORS["inverted"],
            COLORS["inverted"],
            28,
            fill_text=COLORS["white"],
        )

    body.append(rect(1092, 848, 532, 148, COLORS["white"], COLORS["light_grid"], 2, 13))
    body.append(text(1358, 900, "Neutral = protonated pattern", 27, "bold", anchor="middle"))
    body.append(text(1358, 948, "3/9 OK in each state", 26, fill=COLORS["neutral_grey"], anchor="middle"))

    # ------------------------------------------------------------------
    # C. Multi-layer evidence stack
    # ------------------------------------------------------------------
    body.append(
        rect(1715, 45, 1135, 1110, COLORS["panel_fill"], COLORS["panel_border"], 2.5, 22)
    )
    body.append(text(1755, 108, "C. Multi-layer evidence stack", 34, "bold"))

    body.append(rect(1760, 155, 1040, 170, COLORS["white"], COLORS["light_grid"], 2, 14))
    body.append(text(1792, 200, "xTB / protomer robustness", 28, "bold"))
    body.append(text(1815, 246, "neutral: 3/9 OK; protonated: 3/9 OK", 24))
    body.append(text(1815, 290, "protomer window stable at 3 and 5 kcal mol⁻¹", 24))

    body.append(rect(1760, 355, 1040, 250, COLORS["white"], COLORS["light_grid"], 2, 14))
    body.append(text(1792, 398, "Adsorption-aware proxy stress tests", 29, "bold"))
    rows = [
        ("Fe₄ neutral", "favours L6", "inverted"),
        ("Fe₄ protonated", "favours L6", "inverted"),
        ("Fe(110)-like", "favours L6", "inverted"),
    ]
    for i, (layer, favours, status) in enumerate(rows):
        yy = 445 + i * 46
        body.append(text(1815, yy, layer, 23))
        body.append(text(2088, yy, favours, 23, "bold", COLORS["inverted"]))
        body.append(text(2318, yy, status, 23, "bold", COLORS["inverted"]))

    body.append(rect(1800, 552, 960, 50, COLORS["soft_amber"], COLORS["mixed"], 2.0, 10))
    body.append(
        text(
            2280,
            584,
            "finite-cluster stress tests; not adsorption thermodynamics",
            25,
            "bold",
            COLORS["dark_text"],
            "middle",
        )
    )

    # r2SCAN-3c energy panel with dedicated label zones.
    body.append(rect(1760, 635, 1040, 455, COLORS["white"], COLORS["light_grid"], 2, 14))
    body.append(text(1792, 680, "r2SCAN-3c directional sentinel", 29, "bold"))
    body.append(text(1815, 728, "Energy levels (eV)", 24, "bold"))

    body.append(line(1818, 990, 2778, 990, COLORS["light_grid"], 2))
    body.append(line(1818, ENERGY_TOP, 1818, 990, COLORS["light_grid"], 2))
    body.append(text(1800, ENERGY_TOP + 5, "−1.6", 16, fill=COLORS["neutral_grey"], anchor="end"))
    body.append(text(1800, 990, "−5.6", 16, fill=COLORS["neutral_grey"], anchor="end"))

    L3_homo, L3_lumo, L3_gap = -4.7694, -1.9758, 2.7936
    L6_homo, L6_lumo, L6_gap = -5.1715, -3.5666, 1.6049

    energy_panel(
        body,
        2050,
        775,
        "L3",
        L3_homo,
        L3_lumo,
        L3_gap,
        COLORS["ok"],
        COLORS["neutral_grey"],
        2210,
    )
    energy_panel(
        body,
        2480,
        775,
        "L6",
        L6_homo,
        L6_lumo,
        L6_gap,
        COLORS["neutral_grey"],
        COLORS["inverted"],
        2640,
    )

    body.append(rect(1818, 1025, 940, 38, COLORS["soft_teal"], COLORS["ok"], 1.6, 8))
    body.append(
        text(
            2288,
            1051,
            "HOMO success; gap/LUMO inversion retained",
            23,
            "bold",
            COLORS["dark_text"],
            "middle",
        )
    )
    body.append(rect(2000, 1070, 575, 36, COLORS["white"], COLORS["light_grid"], 1.5, 8))
    body.append(
        text(
            2288,
            1094,
            "local node; not universal NO₂ rule",
            22,
            "bold",
            COLORS["dark_text"],
            "middle",
        )
    )

    svg = svg_canvas(W, H, "\n".join(body), "Figure 5 MC02 node")
    outputs = svg_to_outputs(svg, STEM)
    write_checksum_lines(outputs)

    append_manifest(
        {
            "figure_id": "Figure 5",
            "figure_title": "MC02 L3/L6 p-OH/p-NO2 convergent-evidence node",
            "location": "Main text",
            "source_data_files": rel(REG)
            + "; "
            + rel(MASTER)
            + "; "
            + rel(DFT)
            + "; "
            + rel(FE4)
            + "; "
            + rel(FE110),
            "derived_inputs": (
                "compound structure registry and MC02 evidence row; "
                "165% RDKit molecule scale; collision-free r2SCAN-3c label layout"
            ),
            "script": rel(SCRIPT),
            "output_files": "; ".join(rel(path) for path in outputs),
            "sha256": "; ".join(sha256_file(path) for path in outputs),
            "generation_datetime": datetime.datetime.now().isoformat(timespec="seconds"),
            "qc_status": "FINAL_QC_PASS_V13",
            "claim_guardrail": (
                "local MC02 counterexample; not universal NO2 rule; finite clusters "
                "are diagnostic stress tests; r2SCAN-3c is a directional sentinel"
            ),
        }
    )


if __name__ == "__main__":
    main()
