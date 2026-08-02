# v2.0.0-rc3 independent audit summary

**Status: PASS**

- `python reproduce.py`: 35/35 checks passed.
- `python scripts/validation/validate_release_v43_rc3.py`: 481/481 checks passed.
- Active descriptor-concordance table: 36 descriptor pairs, all based on 90 canonical pair-state units.
- Corpus: 7 series, 27 compounds, 45 eligible pairs, 90 pair-state units and 810 provenance calls.
- Equal-series scores reconstructed from seven series rows: raw-nine A0 0.625321239607; family-balanced A0 0.586791383220; primitive A0 0.569387755102; primitive A10 0.564058956916.
- Aggregation difference: +0.055933484505.
- Frozen label-shuffle upper-tail p(+1): A0 0.081344670984; A10 0.063764921252.
- Gap/hardness/softness same-compound nomination: 90/90 for every pairwise comparison.
- Manuscript, SI, Highlights and all active figures are present and checksum-verified.
- Historical rc2 active assets, including the 96-unit helper concordance table, are preserved only under `archive/rc2_active_assets/`.
- Public release remains blocked until a version-specific Zenodo DOI is reserved and patched consistently, and the corresponding-author telephone field is completed.
