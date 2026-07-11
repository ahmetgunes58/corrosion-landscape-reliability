from pathlib import Path
import sys, datetime, csv, math
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from figures.style.clr_figure_style import *
from rdkit.Chem.Draw import rdMolDraw2D
from rdkit.Geometry import Point3D
from figures.scripts._mol_utils import mol_from_smiles, highlight_atoms_and_colors, color_for_label

SCRIPT = PROJECT_ROOT / "figures/scripts/make_figS1_structure_atlas.py"
REG = SOURCE_DIR / "active_registry/compound_structure_registry_v01.csv"
STEM = "FigureS1_structure_atlas_final_v13"

# Designed to print at 180 mm x 227 mm on an A4 portrait page.
# With 15 mm top/bottom margins, a 5 mm figure-caption gap and a 35 mm
# caption block, this occupies the available page area without crowding.
W, H = 1800, 2270
MOL_SCALE = 1.30

def svg_canvas_mm(width_units, height_units, width_mm, height_mm, body, title="CLR figure"):
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width_mm}mm" height="{height_mm}mm" '
        f'viewBox="0 0 {width_units} {height_units}" role="img" aria-label="{esc(title)}">\n'
        f'{arrow_marker()}\n'
        '<rect width="100%" height="100%" fill="white"/>\n'
        f'{body}\n</svg>'
    )

def rotate_2d_coordinates(mol, angle_deg):
    """Rotate an existing RDKit 2D depiction around its centroid.

    Negative angles rotate clockwise, which is used for the ODEW pair.
    The molecule is rotated before drawing, so the SVG image box itself
    remains axis-aligned and cannot protrude beyond the assigned panel area.
    """
    if not angle_deg:
        return mol

    conf = mol.GetConformer()
    xs, ys = [], []
    for i in range(mol.GetNumAtoms()):
        p = conf.GetAtomPosition(i)
        xs.append(float(p.x))
        ys.append(float(p.y))

    cx = sum(xs) / len(xs)
    cy = sum(ys) / len(ys)
    theta = math.radians(float(angle_deg))
    ct, st = math.cos(theta), math.sin(theta)

    for i in range(mol.GetNumAtoms()):
        p = conf.GetAtomPosition(i)
        dx, dy = float(p.x) - cx, float(p.y) - cy
        xr = cx + dx * ct - dy * st
        yr = cy + dx * st + dy * ct
        conf.SetAtomPosition(i, Point3D(xr, yr, 0.0))

    return mol


def mol_svg_scaled(smiles, label="", width=360, height=180, scale=MOL_SCALE, angle_deg=0):
    mol = mol_from_smiles(smiles)
    rotate_2d_coordinates(mol, angle_deg)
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


def drawmol(
    body, df, cid, x, y, w=360, h=180, label_size=29, sub_size=21,
    scale=MOL_SCALE, angle_deg=0
):
    r = df[df.compound_id.eq(cid)].iloc[0]
    mol_svg_text = mol_svg_scaled(
        r.SMILES, r.substituent, w, h, scale=scale, angle_deg=angle_deg
    )
    body.append(svg_image_embed(mol_svg_text, x, y, w, h))
    body.append(text(x + w / 2, y + h + 26, cid, label_size, "bold", anchor="middle"))
    body.append(text(
        x + w / 2,
        y + h + 51,
        r.substituent,
        sub_size,
        fill=color_for_label(r.substituent),
        anchor="middle",
    ))


def panel(body, x, y, w, h, title, title_size=34, subtitle=None):
    body.append(rect(x, y, w, h, COLORS["panel_fill"], COLORS["panel_border"], 2.2, 18))
    body.append(text(x + 24, y + 40, title, title_size, "bold"))
    if subtitle:
        body.append(text(x + 24, y + 70, subtitle, 27, "bold", COLORS["neutral_grey"]))


def main():
    df = pd.read_csv(REG)
    body = []

    # No embedded figure number/title and no caption-like footer.
    # Figure S1 and the full caption belong in the SI document caption block.

    # 1) Upadhyay: 4 + 3 compounds, full-width.
    panel(body, 20, 20, 1760, 505,
          "S_UPAD  Upadhyay 4-aminoantipyrine Schiff-base anchor series")
    for cid, x in zip(["L1", "L2", "L3", "L4"], [45, 475, 905, 1335]):
        drawmol(body, df, cid, x, 70, 380, 175, 29, 21)
    for cid, x in zip(["L5", "L6", "L7"], [255, 710, 1165]):
        drawmol(body, df, cid, x, 285, 380, 175, 29, 21)

    # 2) Dutta: 3 + 2 compounds, full-width.
    panel(body, 20, 545, 1760, 470, "S_DUTTA  Nitro control series")
    for cid, x in zip(["DUT_PBI", "DUT_2APBI", "DUT_2NPBI"], [150, 710, 1270]):
        drawmol(body, df, cid, x, 595, 380, 160, 28, 20)
    for cid, x in zip(["DUT_4APBI", "DUT_4NPBI"], [430, 990]):
        drawmol(body, df, cid, x, 780, 380, 160, 28, 20)

    # 3) Prajila: 3 compounds.
    panel(body, 20, 1035, 1760, 290, "S_PRAJILA  Descriptor-success control series")
    for cid, x in zip(["PRA_HATD", "PRA_MATD", "PRA_DMATD"], [150, 710, 1270]):
        drawmol(body, df, cid, x, 1080, 380, 170, 28, 20)

    # 4) Okey: 4 compounds.
    panel(body, 20, 1345, 1760, 290, "S_OKEY  Support / control Schiff-base series")
    for cid, x in zip(["HMAMB", "HNCAMB", "TMCAMB", "TMCATP"], [45, 475, 905, 1335]):
        drawmol(body, df, cid, x, 1390, 380, 170, 28, 20)

    # 5) Gopi: 4 compounds.
    panel(body, 20, 1655, 1760, 290, "S_GOPI  Support context series")
    for cid, x in zip(["GOP_TA", "GOP_FTA", "GOP_ATA", "GOP_VTA"], [45, 475, 905, 1335]):
        drawmol(body, df, cid, x, 1700, 380, 170, 28, 20)

    # 6) Two compact pair panels.
    panel(body, 20, 1965, 870, 285,
          "S_INDAZOLE  High-similarity", title_size=31,
          subtitle="non-cliff reference pair")
    drawmol(body, df, "AIA", 80, 2040, 340, 145, 29, 20)
    drawmol(body, df, "NIA", 475, 2040, 340, 145, 29, 20)

    panel(body, 910, 1965, 870, 285,
          "S_ODEW  External motivating", title_size=31,
          subtitle="support pair")
    # ODEW structures are intrinsically elongated. Rotate the molecular
    # coordinates 45 degrees clockwise and use a larger local scale so the
    # structures become readable while all labels remain horizontal.
    ODEW_SCALE = 1.65
    drawmol(
        body, df, "NPPABT", 930, 2025, 390, 170, 27, 18,
        scale=ODEW_SCALE, angle_deg=-45
    )
    drawmol(
        body, df, "NPPACH", 1370, 2025, 390, 170, 27, 18,
        scale=ODEW_SCALE, angle_deg=-45
    )

    svg = svg_canvas_mm(W, H, 180, 227, "\n".join(body), "Figure S1 structure atlas - A4 portrait layout")
    outs = svg_to_outputs(svg, STEM)
    write_checksum_lines(outs)
    append_manifest({
        "figure_id": "Figure S1",
        "figure_title": "Structure atlas of the 27 compounds in the condition-matched micro-series registry",
        "location": "Supplementary Information",
        "source_data_files": rel(REG),
        "derived_inputs": "compound structure registry grouped by series; A4 portrait reflow; ODEW pair rotated 45 degrees clockwise and locally enlarged",
        "script": rel(SCRIPT),
        "output_files": "; ".join(rel(p) for p in outs),
        "sha256": "; ".join(sha256_file(p) for p in outs),
        "generation_datetime": datetime.datetime.now().isoformat(timespec="seconds"),
        "qc_status": "FINAL_QC_PASS_V13",
        "claim_guardrail": "structure map only; figure number/title/footer moved to SI caption",
    })


if __name__ == "__main__":
    main()
