
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
from figures.style.clr_figure_style import COLORS

rdDepictor.SetPreferCoordGen(True)

def hex_to_rgb01(hex_color):
    h = str(hex_color).lstrip("#")
    return tuple(int(h[i:i+2], 16)/255.0 for i in (0, 2, 4))

def mol_from_smiles(smiles):
    m = Chem.MolFromSmiles(str(smiles))
    if m is None:
        raise ValueError("Invalid SMILES: " + str(smiles))
    rdDepictor.Compute2DCoords(m)
    return m

def _add_pattern(mol, smarts, atoms, color_map, color):
    patt = Chem.MolFromSmarts(smarts)
    if patt is None:
        return
    for match in mol.GetSubstructMatches(patt):
        for idx in match:
            atoms.add(idx)
            color_map[idx] = hex_to_rgb01(color)

def highlight_atoms_and_colors(mol, label):
    """Return atom indices + per-atom colours.

    Final v10 rule: the colour mapping is chemistry-based and globally
    consistent, not panel-specific:
    OH = green, NO2 = magenta, OMe = blue, NH2/NMe2 = gold, Cl = grey.

    This fixes the L7 p-NMe2 over-highlighting problem and avoids mixed OH/OMe
    colours in Prajila/Gopi structures.
    """
    atoms = set()
    color_map = {}

    # Nitro groups.
    _add_pattern(mol, "[N+](=O)[O-]", atoms, color_map, COLORS["no2"])
    _add_pattern(mol, "[N](=O)=O", atoms, color_map, COLORS["no2"])

    # Dimethylamino NMe2 only: N and its two methyl groups, not core tertiary Ns.
    _add_pattern(mol, "[NX3]([CH3])([CH3])", atoms, color_map, COLORS["nh2"])

    # Methoxy groups.
    _add_pattern(mol, "[OX2][CH3]", atoms, color_map, COLORS["ome"])
    _add_pattern(mol, "[CH3][OX2]", atoms, color_map, COLORS["ome"])

    # Hydroxy groups, including alcohol and phenolic OH. Carbonyl oxygens are not matched.
    for a in mol.GetAtoms():
        if a.GetSymbol() == "O" and a.GetTotalNumHs() >= 1:
            atoms.add(a.GetIdx())
            color_map[a.GetIdx()] = hex_to_rgb01(COLORS["oh"])

    # Primary amines only.
    for a in mol.GetAtoms():
        if a.GetSymbol() == "N" and a.GetTotalNumHs() >= 2 and a.GetFormalCharge() == 0:
            atoms.add(a.GetIdx())
            color_map[a.GetIdx()] = hex_to_rgb01(COLORS["nh2"])

    # Chloro substituents.
    for a in mol.GetAtoms():
        if a.GetSymbol() == "Cl":
            atoms.add(a.GetIdx())
            color_map[a.GetIdx()] = hex_to_rgb01(COLORS["cl"])

    return sorted(atoms), color_map

def color_for_label(label):
    lab = str(label).lower().replace("₂", "2")
    if "no2" in lab or "nitro" in lab:
        return COLORS["no2"]
    if "nme2" in lab or "nh2" in lab or "amino" in lab:
        return COLORS["nh2"]
    if "cl" in lab or "chloro" in lab:
        return COLORS["cl"]
    if "ome" in lab or "methoxy" in lab:
        return COLORS["ome"]
    if "oh" in lab or "hydroxy" in lab or "vanil" in lab:
        return COLORS["oh"]
    return COLORS["neutral_grey"]

def mol_svg(smiles, label="", width=320, height=230):
    mol = mol_from_smiles(smiles)
    ha, colmap = highlight_atoms_and_colors(mol, label)
    drawer = rdMolDraw2D.MolDraw2DSVG(width, height)
    opts = drawer.drawOptions()
    opts.clearBackground = False
    opts.bondLineWidth = 2
    opts.minFontSize = 12
    opts.fixedBondLength = 25
    rdMolDraw2D.PrepareAndDrawMolecule(
        drawer,
        mol,
        highlightAtoms=ha,
        highlightAtomColors=colmap
    )
    drawer.FinishDrawing()
    return drawer.GetDrawingText()
