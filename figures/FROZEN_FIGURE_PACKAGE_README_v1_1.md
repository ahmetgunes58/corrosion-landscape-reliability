# CLR final Q1 figure set — v1.1

This revision closes the final accessibility and structure-atlas issues.

## Changes
- Figure 5A uses a blue/orange colorblind-safer palette.
- Plus/minus symbols supplement color coding.
- Figure 5C explicitly identifies one L3–L6 margin per descriptor axis.
- Figure 1 comparison markers are lighter.
- Figure S1 is divided into two A4-landscape vector pages.
- Balanced 4+3, 3+2 and 2+2 layouts remove orphan structures.
- Numerical IE values are omitted from the structure atlas to maximize readability.

## Regeneration
From the extracted package root:

```bash
python scripts/generate_all_final_figures.py
```

Required packages: pandas, numpy, matplotlib, pillow, cairosvg, rdkit.
