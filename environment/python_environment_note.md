# Python environment note

The scripted reporting layer requires Python 3.10+ with the packages listed in `requirements.txt`.

Recommended Conda installation:

```bash
conda install -c conda-forge pandas numpy matplotlib rdkit pillow cairosvg cairo
```

Verify CairoSVG before generating SVG-derived outputs:

```bash
python -c "import cairosvg; print(cairosvg.__version__)"
```

Generate all figures from the repository root:

```bash
python figures/scripts/make_all_figures.py
```
