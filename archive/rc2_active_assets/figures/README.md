# Figures — canonical v2.0.0-rc2 artwork

The authoritative artwork is the frozen `CLR_Q1_FINAL_FIGURES_v1_1_fix1`
set integrated into manuscript/SI submission candidate v4.2.

## Contents

- `png/`, `pdf/`, `svg/` — Figures 1-5 and landscape Figures S1a-S1b;
- `source_data/` — exact tables and 27-compound structure registry used by the scripts;
- `scripts/` — repository-adapted figure-regeneration scripts;
- `FINAL_CAPTIONS_v4_2.md` — manuscript/SI captions;
- `FIGURE_FREEZE_NOTE_v1_1_fix1.md` — authority and scope statement;
- `CLR_FINAL_FIGURE_CONTACT_SHEET_v1_1.png` — review contact sheet.

PDF and SVG are vector outputs. PNG files are high-resolution review and DOCX
integration copies. Figure 5 uses blue/orange plus/minus encoding. Figure 1C
contains the corrected source-reported ordering `HATD < MATD < DMATD`.

## Regeneration

From this `figures/` directory:

```bash
python scripts/generate_all_final_figures.py
```

Required packages are listed in `../environment/requirements.txt`. The scripts regenerate artwork only (they do not overwrite repository documentation or package nested ZIPs) and
regenerate seven figures in three formats from the bundled source data. The
release audit compares regenerated PNG pixels with the frozen release copies.
