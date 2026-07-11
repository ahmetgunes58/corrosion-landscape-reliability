# Scripted figure layer v13

Generate the Graphical Abstract, Figures 1–5 and Figure S1 with:

```bash
python figures/scripts/make_all_figures.py
```

All scripts use release-relative source paths and write to the same standardized directories:

```text
figures/output_final/svg/
figures/output_final/pdf/
figures/output_final/png/
figures/output_final/tiff/
```

Canonical filenames end in `final_v13`. The generator removes stale generated files before rebuilding and verifies that all 28 expected outputs exist.

Figure provenance, captions, source mapping, visual QC and hashes are stored in `figures/provenance/`. Raw TIFF files are regenerated locally and distributed in the compressed submission bundle under `figures/submission_tiff/` because individual TIFFs may exceed GitHub's file-size limit.

Rebuild the compressed submission TIFF archive after figure generation with:

```bash
python figures/scripts/package_submission_tiffs.py
```
