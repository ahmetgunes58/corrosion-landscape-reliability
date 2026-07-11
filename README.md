# Corrosion Landscape Reliability

Version: **1.0.1**
Prepared: **2026-07-11**
Status: **Correction release v1.0.1; Fe4 direction-audit labels corrected with regression validation**

## Associated manuscript

> Local descriptor reliability in condition-matched corrosion-inhibitor micro-series: a cliff-aware diagnostic and a robust p-NO₂ counterexample

Author: **Ahmet Güneş**
Affiliation: National Defence University, Turkish Naval Academy, Department of Basic Sciences, 34942 Tuzla, Istanbul, Türkiye
ORCID: 0000-0003-0966-4025

## Scientific purpose

This repository supports a condition-matched, pair-resolved, activity-cliff-aware audit of local descriptor and adsorption-proxy direction reliability in corrosion-inhibitor micro-series.

The calibrated central claim is that descriptor/proxy direction reliability is local, pair-specific, descriptor-class-dependent, protonation-dependent and model-sensitive. The repository does **not** claim global descriptor failure at activity cliffs, a universal p-NO₂ rule, periodic adsorption thermodynamics, a full-corpus DFT benchmark or a universal predictive QSAR model.

## Contents

```text
source_data/                 Frozen curated tables and audit outputs
scripts/analysis/            Holm multiplicity-control regeneration
scripts/validation/          Scientific, structure and checksum validation
figures/scripts/             Canonical GA, Figure 1–5 and Figure S1 generators
figures/style/               Shared visual style and palette
figures/output_final/        Standardized v13 PDF/SVG/PNG outputs
figures/submission_tiff/     Compressed 600-dpi TIFF submission bundle
figures/provenance/          v13 manifests, captions, visual QC and hashes
environment/                 Python dependency list and environment note
docs/                        Scope, provenance, release and submission documentation
```

## Reproduce and validate

Install the Python dependencies listed in `environment/requirements.txt`. On Windows, the complete reporting-layer rebuild and validation sequence is:

```bat
run_figures_windows.bat
```

The equivalent cross-platform sequence is:

```bash
python figures/scripts/make_all_figures.py
python figures/scripts/package_submission_tiffs.py
python scripts/validation/validate_release.py
python scripts/validation/rebuild_release_manifests.py
python scripts/validation/verify_checksums.py
python scripts/validation/check_upload_readiness.py
```

All figure scripts write to the same standardized directories:

```text
figures/output_final/{svg,pdf,png,tiff}
```

The canonical outputs use `final_v13` filenames. Raw TIFFs are generated locally but are not tracked individually because some exceed GitHub's file-size limit; the complete set is provided in `figures/submission_tiff/CLR_JML_submission_figures_v13_tiff.zip`.

The validation layer checks the manuscript-facing frozen numerical summaries, the v13 figure layer and the release structure. The reporting, validation and figure layers are script-reproducible; the release does not rerun the underlying quantum-chemical calculations or redistribute third-party executables. `SHA256SUMS.tsv` is an integrity manifest for the current frozen release state. After any intentional figure or metadata rebuild, regenerate `MANIFEST.tsv` and `SHA256SUMS.tsv` before verification.

## Claim guardrails

- No raw cross-source inhibition-efficiency pooling.
- No universal descriptor-validity or cliff-failure claim.
- MC02 is a bounded local counterexample, not a universal p-NO₂ rule.
- Fe₄ and finite Fe(110)-like results are diagnostic finite-cluster proxies, not periodic adsorption thermodynamics.
- r2SCAN-3c is a selected directional sentinel, not a full benchmark.
- Explicit chloride bridging, hydrogen-bond networks, competitive adsorption and film packing were not computed.

## Licensing

- Code: MIT License (`LICENSE`; compatibility copy: `LICENSE-CODE`)
- Author-generated curation, derived tables, documentation and figure provenance: CC BY 4.0 (`LICENSE-DATA.md`)

The underlying literature sources retain their original copyright and must be cited as listed in the associated manuscript.

## Repository identifiers

- GitHub: https://github.com/ahmetgunes58/corrosion-landscape-reliability
- Versioned Zenodo DOI: https://doi.org/10.5281/zenodo.21314253
- Release tag: `v1.0.1`
- Data, documentation and author-generated figure provenance: CC BY 4.0
- Code: MIT License

Version 1.0.1 is the correction release associated with https://doi.org/10.5281/zenodo.21314253. The immutable v1.0.0 archive remains available at https://doi.org/10.5281/zenodo.21309691.

## Correction in v1.0.1

Version 1.0.1 corrects the Fe4 direction-audit ground-truth labels. In v1.0.0,
`observed_higher_IE` was carried as `i` for every Fe4 row instead of being derived
from `IE_i` and `IE_j`. The Fe4 interaction energies and selected orientations are
unchanged. The corrected Fe4 result is 3/7 OK in both neutral and lowest-energy
protonated states; MC02, MC04, MC05 and MC12 are wrong, while MC06, MC07 and MC08
are correct. The descriptor audit (864 calls), cliff-control statistics, finite
Fe(110)-like sentinel, r2SCAN-3c sentinel and MC02-specific figure content are
unchanged. Full scope and provenance are documented in
`source_data/adsorption_proxy/fe4/FE4_DIRECTION_CORRECTION_v1.0.1.md`.
